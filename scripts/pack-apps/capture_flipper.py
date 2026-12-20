#!/usr/bin/env python3
"""
Phase 2 helper: batch-capture missing pack app screenshots over USB from a connected Flipper Zero.
Zero Flipper Catalog API calls — uses Flipper's local serial RPC interface (qFlipper format: 512x256 #FE8A2C PNG).

Requirements:
  - Flipper Zero connected via USB with an Unleashed `e` build installed (so /ext/apps/.../*.fap exist)
  - Close qFlipper and any Flipper Lab browser tab
  - Python packages: pyserial, pillow, flipperzero-protobuf (or ufbt's bundled flipper.utils.cdc + protobuf)

Usage:
  python3 scripts/pack-apps/capture_flipper.py --missing-only
  python3 scripts/pack-apps/capture_flipper.py --appid protopirate --delay 2.0
  python3 scripts/pack-apps/capture_flipper.py --pack base --missing-only
"""
import argparse
import glob
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_APPS = Path(__file__).resolve().parent / "raw-apps.json"
SCREENS_DIR = ROOT / "docs/public/pack/screens"

FG_RGB = (0, 0, 0)
BG_RGB = (0xFE, 0x8A, 0x2C)


def find_flipper_port() -> str | None:
    for pattern in ("/dev/cu.usbmodemflip_*", "/dev/cu.usbmodem*", "/dev/ttyACM*"):
        matches = sorted(glob.glob(pattern))
        if matches:
            return matches[0]
    return None


def decode_frame_to_png(frame_bytes: bytes, out_path: Path, orientation: int = 0, scale: int = 4):
    """Decode Flipper 128x64 1-bit u8g2 framebuffer into a qFlipper-identical 512x256 RGB PNG."""
    from PIL import Image

    if len(frame_bytes) < 1024:
        raise ValueError(f"Expected 1024-byte framebuffer, got {len(frame_bytes)}")

    img = Image.new("RGB", (128, 64), BG_RGB)
    px = img.load()
    for y in range(64):
        page = y // 8
        bit = 1 << (y % 8)
        row_off = page * 128
        for x in range(128):
            if frame_bytes[row_off + x] & bit:
                px[x, y] = FG_RGB

    # Match qFlipper orientation transforms (0=H, 1=H_FLIP, 2=V, 3=V_FLIP)
    if orientation == 1:
        img = img.rotate(180, expand=True)
    elif orientation == 2:
        img = img.rotate(90, expand=True)
    elif orientation == 3:
        img = img.rotate(270, expand=True)

    img = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
    img.save(out_path, optimize=True)


def main():
    ap = argparse.ArgumentParser(description="Capture missing pack app screenshots from a USB-connected Flipper Zero")
    ap.add_argument("--port", help="Serial port (auto-detected if omitted)")
    ap.add_argument("--pack", choices=("base", "extra", "all"), default="all")
    ap.add_argument("--appid", help="Capture a single appid")
    ap.add_argument("--missing-only", action="store_true", help="Skip apps that already have a screenshot")
    ap.add_argument("--delay", type=float, default=1.6, help="Seconds to wait after launching each app (default: 1.6)")
    ap.add_argument("--dry-run", action="store_true", help="List apps that would be captured without connecting")
    args = ap.parse_args()

    apps = json.loads(RAW_APPS.read_text(encoding="utf-8"))
    targets = []
    for a in apps:
        if args.appid and a["appid"] != args.appid:
            continue
        if args.pack != "all" and a["pack"] != args.pack:
            continue
        dst = SCREENS_DIR / f"{a['appid']}.png"
        if args.missing_only and dst.exists():
            continue
        sd_path = (
            f"/ext/apps/{a['category']}/{a['subcategory']}/{a['appid']}.fap"
            if a.get("subcategory")
            else f"/ext/apps/{a['category']}/{a['appid']}.fap"
        )
        targets.append((a["appid"], a["name"], sd_path, dst))

    print(f"Targets: {len(targets)} apps")
    if args.dry_run:
        for appid, name, sd_path, _ in targets[:30]:
            print(f"  {appid}: {sd_path} ({name})")
        if len(targets) > 30:
            print(f"  ... and {len(targets) - 30} more")
        return

    port = args.port or find_flipper_port()
    if not port:
        print("ERROR: No Flipper Zero detected on USB. Plug in your Flipper and close qFlipper.", file=sys.stderr)
        sys.exit(1)

    # Try flipper_rpc / ufbt protobuf stack
    try:
        import serial  # noqa: F401
        from PIL import Image  # noqa: F401
    except ImportError as e:
        print(f"ERROR: Missing dependency ({e}). Install with: pip3 install pyserial pillow", file=sys.stderr)
        sys.exit(1)

    try:
        from flipper.storage import FlipperStorage  # type: ignore
    except ImportError:
        # Try locating Flipper protobuf helper in ufbt / firmware scripts
        print(
            "NOTE: Run this with the Unleashed firmware python venv (which includes Flipper RPC protobufs), e.g.:\n"
            "  PYTHONPATH=~/Documents/mxstudios/unleashed-firmware/scripts python3 scripts/pack-apps/capture_flipper.py --missing-only",
            file=sys.stderr,
        )
        sys.exit(1)

    # RPC capture loop using firmware's FlipperProto (if available)
    from flipper.utils.cdc import resolve_port  # type: ignore
    from flipper.app import Main  # noqa: F401
    import serial
    from google.protobuf.internal.encoder import _VarintBytes
    from google.protobuf.internal.decoder import _DecodeVarint32
    from flipper.assets import flipper_pb2, application_pb2, gui_pb2  # type: ignore

    SCREENS_DIR.mkdir(parents=True, exist_ok=True)
    ser = serial.Serial(port, baudrate=230400, timeout=2.0)

    def start_rpc():
        ser.write(b"\r\nstart_rpc_session\r")
        ser.flush()
        time.sleep(0.3)
        ser.reset_input_buffer()

    cmd_id = 1

    def send_req(req):
        nonlocal cmd_id
        req.command_id = cmd_id
        cmd_id += 1
        raw = req.SerializeToString()
        ser.write(_VarintBytes(len(raw)) + raw)
        ser.flush()

    def recv_msg(timeout=3.0):
        buf = bytearray()
        deadline = time.time() + timeout
        while time.time() < deadline:
            chunk = ser.read(ser.in_waiting or 1)
            if chunk:
                buf.extend(chunk)
                try:
                    msg_len, pos = _DecodeVarint32(buf, 0)
                    if len(buf) >= pos + msg_len:
                        msg = flipper_pb2.Main()
                        msg.ParseFromString(bytes(buf[pos : pos + msg_len]))
                        return msg
                except Exception:
                    pass
        return None

    start_rpc()
    ok, fail = 0, 0
    for idx, (appid, name, sd_path, dst) in enumerate(targets, 1):
        print(f"[{idx}/{len(targets)}] {appid} ({sd_path}) ...", end=" ", flush=True)
        try:
            # 1. Start app
            req = flipper_pb2.Main(app_start_request=application_pb2.StartRequest(name=sd_path, args=""))
            send_req(req)
            resp = recv_msg(timeout=4.0)
            if not resp or resp.command_status != flipper_pb2.OK:
                print("START_FAIL")
                fail += 1
                continue

            time.sleep(args.delay)

            # 2. Grab screen frame via stream start -> 1 frame -> stop
            send_req(flipper_pb2.Main(gui_start_screen_stream_request=gui_pb2.StartScreenStreamRequest()))
            frame_data = None
            orientation = 0
            for _ in range(5):
                m = recv_msg(timeout=2.0)
                if m and m.WhichOneof("content") == "gui_screen_frame":
                    frame_data = m.gui_screen_frame.data
                    orientation = int(m.gui_screen_frame.orientation)
                    break
            send_req(flipper_pb2.Main(gui_stop_screen_stream_request=gui_pb2.StopScreenStreamRequest()))
            recv_msg(timeout=1.0)

            # 3. Exit app
            send_req(flipper_pb2.Main(app_exit_request=application_pb2.AppExitRequest()))
            recv_msg(timeout=2.0)
            time.sleep(0.4)

            if frame_data and len(frame_data) >= 1024:
                decode_frame_to_png(frame_data, dst, orientation=orientation)
                print("OK")
                ok += 1
            else:
                print("NO_FRAME")
                fail += 1
        except Exception as e:
            print(f"ERR ({e})")
            fail += 1

    ser.close()
    print(f"Done: captured {ok}, failed {fail}. Run `npm run pack:generate` to update wiki pages.")


if __name__ == "__main__":
    main()
