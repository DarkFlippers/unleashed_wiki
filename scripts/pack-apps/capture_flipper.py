#!/usr/bin/env python3
"""
Batch-capture missing pack app screenshots over USB from a connected Flipper Zero.
Zero Flipper Catalog API calls — pure Flipper serial RPC (qFlipper 512x256 #FE8A2C PNG).

Features:
- Self-contained protobuf wire encoder/decoder (only needs pyserial + Pillow; works with ufbt's python3)
- Auto-discovers actual /ext/apps/**/*.fap paths on the Flipper SD card
- Skips USB-gadget-switching apps by default so serial RPC never drops mid-batch (--include-usb to override)
- Verifies each captured frame differs from desktop and isn't blank
- Robust multi-step app exit (app_exit -> BACK short/long -> lock status polling)

Usage:
  /Users/masterx/.ufbt/toolchain/arm64-darwin/bin/python3 scripts/pack-apps/capture_flipper.py --list-sd
  /Users/masterx/.ufbt/toolchain/arm64-darwin/bin/python3 scripts/pack-apps/capture_flipper.py --appid z5flip
  /Users/masterx/.ufbt/toolchain/arm64-darwin/bin/python3 scripts/pack-apps/capture_flipper.py --missing-only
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

# Apps that switch USB profile (HID/MSC/MIDI/Audio/CCID/CMSIS-DAP/FTDI) and would drop USB serial RPC
USB_DISRUPTIVE_APPIDS = {
    "flip_tdi",
    "dap_link",
    "bc_scanner",
    "air_mouse",
    "vgm_air_mouse",
    "flipper_wedge",
    "mass_storage",
    "usb_i2s",
    "usb_midi",
    "zerofido",
    "cli_bridge",
}


# ── Minimal Protobuf Wire Codec ─────────────────────────────────────────────────

def encode_varint(n: int) -> bytes:
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def decode_varint(buf: bytes | bytearray, pos: int) -> tuple[int, int]:
    shift = 0
    val = 0
    while pos < len(buf):
        b = buf[pos]
        pos += 1
        val |= (b & 0x7F) << shift
        if not (b & 0x80):
            return val, pos
        shift += 7
    raise EOFError("Truncated varint")


def pb_varint(field: int, val: int) -> bytes:
    return encode_varint((field << 3) | 0) + encode_varint(val)


def pb_bytes(field: int, data: bytes) -> bytes:
    return encode_varint((field << 3) | 2) + encode_varint(len(data)) + data


def pb_str(field: int, s: str) -> bytes:
    return pb_bytes(field, s.encode("utf-8"))


def parse_fields(data: bytes) -> list[tuple[int, int, int | bytes]]:
    pos = 0
    out = []
    n = len(data)
    while pos < n:
        tag, pos = decode_varint(data, pos)
        field = tag >> 3
        wt = tag & 7
        if wt == 0:
            val, pos = decode_varint(data, pos)
            out.append((field, wt, val))
        elif wt == 2:
            ln, pos = decode_varint(data, pos)
            if pos + ln > n:
                raise EOFError("Truncated length-delimited field")
            out.append((field, wt, data[pos : pos + ln]))
            pos += ln
        elif wt == 5:
            pos += 4
        elif wt == 1:
            pos += 8
        else:
            raise ValueError(f"Unsupported wire type {wt}")
    return out


# ── Flipper RPC Client ──────────────────────────────────────────────────────────

class FlipperRPC:
    def __init__(self, port: str):
        import serial
        self.port = port
        self.ser = serial.Serial(port, baudrate=230400, timeout=0.15)
        self.buf = bytearray()
        self.cmd_id = 1
        self.last_frame: tuple[bytes, int] | None = None
        self.frame_seq = 0
        self.app_state: int | None = None
        self._start_rpc()

    def _start_rpc(self):
        # Clear CLI prompt and switch to protobuf RPC mode
        self.ser.reset_input_buffer()
        self.ser.write(b"\r\n")
        self.ser.flush()
        time.sleep(0.15)
        self.ser.reset_input_buffer()
        self.ser.write(b"start_rpc_session\r")
        self.ser.flush()
        deadline = time.time() + 2.0
        seen = bytearray()
        while time.time() < deadline:
            chunk = self.ser.read(self.ser.in_waiting or 1)
            if chunk:
                seen.extend(chunk)
                if b"\n" in seen:
                    break
        time.sleep(0.1)
        self.ser.reset_input_buffer()
        self.buf.clear()

    def close(self):
        try:
            # Stop session cleanly so CLI returns
            self._send_raw(pb_varint(1, self._next_id()) + pb_bytes(19, b""))
            time.sleep(0.1)
        except Exception:
            pass
        try:
            self.ser.close()
        except Exception:
            pass

    def _next_id(self) -> int:
        cid = self.cmd_id
        self.cmd_id += 1
        return cid

    def _send_raw(self, payload: bytes):
        self.ser.write(encode_varint(len(payload)) + payload)
        self.ser.flush()

    def _read_one_msg(self, timeout: float = 2.0) -> dict | None:
        deadline = time.time() + timeout
        while time.time() < deadline:
            # Try decoding from existing buffer first
            if self.buf:
                try:
                    msg_len, pos = decode_varint(self.buf, 0)
                    if len(self.buf) >= pos + msg_len:
                        raw = bytes(self.buf[pos : pos + msg_len])
                        del self.buf[: pos + msg_len]
                        return self._decode_main(raw)
                except EOFError:
                    pass
            chunk = self.ser.read(max(1, self.ser.in_waiting))
            if chunk:
                self.buf.extend(chunk)
        return None

    def _decode_main(self, raw: bytes) -> dict:
        msg = {"command_id": 0, "status": 0, "has_next": False, "content": {}}
        for field, wt, val in parse_fields(raw):
            if field == 1 and wt == 0:
                msg["command_id"] = val
            elif field == 2 and wt == 0:
                msg["status"] = val
            elif field == 3 and wt == 0:
                msg["has_next"] = bool(val)
            else:
                msg["content"][field] = val
        # Handle async screen frames (field 22) and app state updates (field 58)
        if 22 in msg["content"]:
            fdata = b""
            orient = 0
            for f, wt, v in parse_fields(msg["content"][22]):
                if f == 1 and wt == 2:
                    fdata = v
                elif f == 2 and wt == 0:
                    orient = int(v)
            if len(fdata) >= 1024:
                self.last_frame = (fdata[:1024], orient)
                self.frame_seq += 1
        if 58 in msg["content"]:
            for f, wt, v in parse_fields(msg["content"][58]):
                if f == 1 and wt == 0:
                    self.app_state = int(v)
        return msg

    def pump(self, duration: float):
        """Drain incoming async screen frames / events for `duration` seconds."""
        deadline = time.time() + duration
        while time.time() < deadline:
            rem = max(0.02, min(0.15, deadline - time.time()))
            self._read_one_msg(timeout=rem)

    def request(self, field: int, body: bytes = b"", timeout: float = 4.0) -> list[dict]:
        cid = self._next_id()
        self._send_raw(pb_varint(1, cid) + pb_bytes(field, body))
        responses = []
        deadline = time.time() + timeout
        while time.time() < deadline:
            msg = self._read_one_msg(timeout=max(0.1, deadline - time.time()))
            if msg is None:
                break
            if msg["command_id"] == cid:
                responses.append(msg)
                if not msg["has_next"]:
                    break
        return responses

    def ping(self) -> bool:
        res = self.request(5, b"", timeout=3.0)
        return bool(res and res[0]["status"] == 0)

    def unlock_desktop(self):
        self.request(67, b"", timeout=2.0)

    def start_screen_stream(self) -> bool:
        res = self.request(20, b"", timeout=3.0)
        return bool(res and res[0]["status"] == 0)

    def stop_screen_stream(self):
        self.request(21, b"", timeout=2.0)

    def send_key(self, key: int, itype: int):
        body = pb_varint(1, key) + pb_varint(2, itype)
        self.request(23, body, timeout=1.5)

    def press_key(self, key: int, long_press: bool = False):
        # InputKey: UP=0, DOWN=1, RIGHT=2, LEFT=3, OK=4, BACK=5
        # InputType: PRESS=0, RELEASE=1, SHORT=2, LONG=3
        self.send_key(key, 0)
        time.sleep(0.45 if long_press else 0.05)
        self.send_key(key, 3 if long_press else 2)
        time.sleep(0.05)
        self.send_key(key, 1)

    def press_back(self, long_press: bool = False):
        self.press_key(5, long_press=long_press)

    def is_app_locked(self) -> bool:
        res = self.request(17, b"", timeout=2.0)
        if not res:
            return False
        raw = res[0]["content"].get(18, b"")
        for f, wt, v in parse_fields(raw):
            if f == 1 and wt == 0:
                return bool(v)
        return False

    def app_start(self, fap_path: str) -> int:
        body = pb_str(1, fap_path)
        res = self.request(16, body, timeout=6.0)
        if not res:
            return -1
        return int(res[0]["status"])

    def app_exit(self) -> int:
        res = self.request(47, b"", timeout=3.0)
        if not res:
            return -1
        return int(res[0]["status"])

    def reboot_os(self):
        """Soft reboot Flipper Zero back to OS (RebootMode.OS = 0)."""
        try:
            self._send_raw(pb_varint(1, self._next_id()) + pb_bytes(31, b""))
        except Exception:
            pass

    def force_exit_to_desktop(self) -> bool:
        """Reliably exit any running FAP and return to unlocked desktop (BACK-only, never OK)."""
        if not self.is_app_locked():
            return True
        self.app_exit()
        self.pump(0.4)
        if not self.is_app_locked():
            return True
        # Alternate BACK short and BACK long (handles submenus, file browsers, and long-press-back apps)
        for is_long in (False, True, False, True, False, True, False, True):
            self.press_key(5, long_press=is_long)
            self.pump(0.4)
            if not self.is_app_locked():
                return True
        return not self.is_app_locked()

    def list_dir(self, path: str) -> list[tuple[int, str]]:
        """Returns list of (type: 0=FILE 1=DIR, name)."""
        res = self.request(7, pb_str(1, path), timeout=5.0)
        entries = []
        for msg in res:
            if msg["status"] != 0:
                continue
            lr = msg["content"].get(8, b"")
            for f, wt, v in parse_fields(lr):
                if f == 1 and wt == 2:
                    ftype = 0
                    fname = ""
                    for ff, fwt, fv in parse_fields(v):
                        if ff == 1 and fwt == 0:
                            ftype = int(fv)
                        elif ff == 2 and fwt == 2:
                            fname = fv.decode("utf-8", errors="replace")
                    if fname:
                        entries.append((ftype, fname))
        return entries

    def discover_faps(self, root: str = "/ext/apps") -> dict[str, str]:
        """Recursively find all .fap files on the Flipper SD card -> {stem: full_path}."""
        found = {}
        queue = [root]
        while queue:
            cur = queue.pop(0)
            for ftype, name in self.list_dir(cur):
                full = f"{cur}/{name}"
                if ftype == 1:
                    queue.append(full)
                elif name.endswith(".fap"):
                    stem = name[:-4]
                    found[stem] = full
        return found


# ── Image Helpers ───────────────────────────────────────────────────────────────

def find_flipper_port() -> str | None:
    try:
        import serial.tools.list_ports
        for p in serial.tools.list_ports.comports():
            if (p.vid == 0x0483 and p.pid == 0x5740) or "flip_" in (p.device or "").lower():
                return p.device
    except Exception:
        pass
    for pattern in ("/dev/cu.usbmodemflip_*", "/dev/ttyACM*"):
        matches = sorted(glob.glob(pattern))
        if matches:
            return matches[0]
    return None


def is_blank_frame(frame_bytes: bytes) -> bool:
    """True if frame is all-0x00 (all orange) or all-0xFF (all black) or nearly empty (<12 pixels)."""
    set_bits = sum(bin(b).count("1") for b in frame_bytes[:1024])
    return set_bits < 12 or set_bits > (128 * 64 - 12)


def decode_frame_to_png(frame_bytes: bytes, out_path: Path, orientation: int = 0, scale: int = 4):
    from PIL import Image
    img = Image.new("RGB", (128, 64), BG_RGB)
    px = img.load()
    for y in range(64):
        page = y // 8
        bit = 1 << (y % 8)
        row_off = page * 128
        for x in range(128):
            if frame_bytes[row_off + x] & bit:
                px[x, y] = FG_RGB
    # Keep screenshots landscape 512x256 (vertical apps lie on their side so 2:1 cards don't clip them)
    if orientation == 1:
        img = img.rotate(180, expand=True)
    img = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
    img.save(out_path, optimize=True)


# ── Main ────────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description="Capture missing pack app screenshots via Flipper Zero USB RPC")
    ap.add_argument("--port", help="Serial port (auto-detected if omitted)")
    ap.add_argument("--pack", choices=("base", "extra", "all"), default="all")
    ap.add_argument("--appid", help="Capture a single appid (or comma-separated list)")
    ap.add_argument("--missing-only", action="store_true", help="Skip apps that already have a screenshot")
    ap.add_argument("--include-usb", action="store_true", help="Include USB-reconfiguring apps")
    ap.add_argument("--delay", type=float, default=1.4, help="Seconds to wait after launching each app (default: 1.4)")
    ap.add_argument("--list-sd", action="store_true", help="Only list how many pack .fap files exist on the SD card")
    ap.add_argument("--limit", type=int, default=0, help="Stop after N captures (0 = no limit)")
    args = ap.parse_args()

    port = args.port or find_flipper_port()
    if not port:
        print("ERROR: No Flipper Zero detected on USB.", file=sys.stderr)
        sys.exit(1)

    apps = json.loads(RAW_APPS.read_text(encoding="utf-8"))
    rpc = FlipperRPC(port)
    if not rpc.ping():
        print("ERROR: Flipper did not respond to RPC ping. Close qFlipper/Flipper Lab.", file=sys.stderr)
        rpc.close()
        sys.exit(1)

    rpc.unlock_desktop()
    if not rpc.force_exit_to_desktop():
        print("An app is still open on Flipper -> soft rebooting to OS...")
        rpc.reboot_os()
        rpc.close()
        time.sleep(5.0)
        port = find_flipper_port()
        if not port:
            print("ERROR: Flipper did not reconnect after reboot.", file=sys.stderr)
            sys.exit(1)
        rpc = FlipperRPC(port)
        rpc.ping()
        rpc.unlock_desktop()

    print(f"Connected to Flipper on {port}. Scanning /ext/apps on SD card...")
    sd_faps = rpc.discover_faps("/ext/apps")
    print(f"Found {len(sd_faps)} .fap files on SD card.")

    if args.list_sd:
        matched = [a for a in apps if a["appid"] in sd_faps]
        missing_sd = [a["appid"] for a in apps if a["appid"] not in sd_faps]
        need_cap = [a for a in matched if not (SCREENS_DIR / f"{a['appid']}.png").exists()]
        print(f"Pack apps on SD: {len(matched)}/{len(apps)}; Missing from SD: {len(missing_sd)}")
        print(f"Missing screenshots available on SD: {len(need_cap)}")
        if missing_sd[:25]:
            print("Sample not on SD:", missing_sd[:25])
        rpc.close()
        return

    wanted_ids = set(x.strip() for x in args.appid.split(",") if x.strip()) if args.appid else None
    targets = []
    skipped_usb = []
    not_on_sd = []

    for a in apps:
        appid = a["appid"]
        if wanted_ids and appid not in wanted_ids:
            continue
        if args.pack != "all" and a["pack"] != args.pack:
            continue
        dst = SCREENS_DIR / f"{appid}.png"
        if args.missing_only and dst.exists():
            continue
        if appid not in sd_faps:
            not_on_sd.append(appid)
            continue
        is_usb = (a["category"] == "USB") or (appid in USB_DISRUPTIVE_APPIDS)
        if is_usb and not args.include_usb and not wanted_ids:
            skipped_usb.append(appid)
            continue
        targets.append((appid, a["name"], sd_faps[appid], dst))

    if args.limit > 0:
        targets = targets[: args.limit]

    print(f"Capturing {len(targets)} apps (skipped_usb={len(skipped_usb)}, not_on_sd={len(not_on_sd)})")
    SCREENS_DIR.mkdir(parents=True, exist_ok=True)

    rpc.start_screen_stream()
    rpc.pump(0.4)
    desktop_frame = rpc.last_frame[0] if rpc.last_frame else None

    def reconnect(prev_rpc, do_reboot=False):
        if do_reboot:
            try:
                prev_rpc.reboot_os()
            except Exception:
                pass
        try:
            prev_rpc.close()
        except Exception:
            pass
        time.sleep(4.5 if do_reboot else 2.5)
        for _ in range(15):
            np = find_flipper_port()
            if np:
                try:
                    nr = FlipperRPC(np)
                    if nr.ping():
                        nr.unlock_desktop()
                        nr.force_exit_to_desktop()
                        nr.start_screen_stream()
                        nr.pump(0.5)
                        return nr
                    nr.close()
                except Exception:
                    pass
            time.sleep(1.0)
        return None

    ok, failed = [], []
    for idx, (appid, name, fap_path, dst) in enumerate(targets, 1):
        print(f"[{idx}/{len(targets)}] {appid} ...", end=" ", flush=True)
        try:
            if not rpc.force_exit_to_desktop():
                print("LOCKED_BEFORE -> rebooting")
                rpc = reconnect(rpc, do_reboot=True)
                if not rpc:
                    print("  Flipper did not reconnect; stopping.")
                    break
                desktop_frame = rpc.last_frame[0] if rpc.last_frame else desktop_frame

            rpc.pump(0.2)
            desktop_frame = rpc.last_frame[0] if rpc.last_frame else desktop_frame
            seq_before = rpc.frame_seq

            st = rpc.app_start(fap_path)
            if st != 0:
                print(f"START_ERR({st})")
                failed.append((appid, f"start_err_{st}"))
                if st in (-1, 17):
                    rpc = reconnect(rpc, do_reboot=True)
                    if not rpc:
                        print("  Flipper did not reconnect; stopping.")
                        break
                    desktop_frame = rpc.last_frame[0] if rpc.last_frame else desktop_frame
                continue

            # Wait for app to render and settle past splash/loading screen
            rpc.pump(args.delay)

            # If frame is still identical to desktop or blank, wait a little longer
            if rpc.last_frame and (rpc.last_frame[0] == desktop_frame or is_blank_frame(rpc.last_frame[0])):
                rpc.pump(1.2)

            frame_tuple = rpc.last_frame
            exited = rpc.force_exit_to_desktop()

            if not frame_tuple or rpc.frame_seq == seq_before:
                print(f"NO_FRAME (exit={exited})")
                failed.append((appid, "no_frame"))
            elif frame_tuple[0] == desktop_frame:
                print(f"DESKTOP_ONLY (exit={exited})")
                failed.append((appid, "desktop_only"))
            elif is_blank_frame(frame_tuple[0]):
                print(f"BLANK (exit={exited})")
                failed.append((appid, "blank"))
            else:
                decode_frame_to_png(frame_tuple[0], dst, orientation=frame_tuple[1])
                print(f"OK (orient={frame_tuple[1]})")
                ok.append(appid)

            if not exited:
                print("  App stuck on exit -> soft rebooting to OS...")
                rpc = reconnect(rpc, do_reboot=True)
                if not rpc:
                    print("  Flipper did not reconnect; stopping.")
                    break
                desktop_frame = rpc.last_frame[0] if rpc.last_frame else desktop_frame
        except Exception as e:
            print(f"EXC({e})")
            failed.append((appid, f"exc:{e}"))
            rpc = reconnect(rpc, do_reboot=False)
            if not rpc:
                print("  Serial lost and Flipper did not reconnect; stopping.")
                break
            desktop_frame = rpc.last_frame[0] if rpc.last_frame else desktop_frame

    if rpc:
        try:
            rpc.stop_screen_stream()
        except Exception:
            pass
        rpc.close()

    print(f"\nSummary: captured={len(ok)}, failed={len(failed)}, skipped_usb={len(skipped_usb)}, not_on_sd={len(not_on_sd)}")
    if failed:
        print("Failed:", failed)
    if skipped_usb:
        print("Skipped USB-disruptive:", skipped_usb)
    if not_on_sd:
        print("Not on SD:", not_on_sd[:40], ("..." if len(not_on_sd) > 40 else ""))


if __name__ == "__main__":
    main()
