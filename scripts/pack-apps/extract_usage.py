#!/usr/bin/env python3
"""
Extract factual usage data for each pack app directly from unleashed-extra-pack:
- Full README / .catalog/README sections (Usage, Controls, Wiring, Setup, Features)
- In-app menu items (submenu_add_item, menu_add_item, variable_item_list_add)
- In-app help/about/wiring strings (widget_add_text_scroll_element, text_box_set_text)
- SD card paths & file extensions (APP_DATA_PATH, EXT_PATH, STORAGE_APP_DATA_PATH_PREFIX)
- Hardware/GPIO interfaces used (USART/LPUART, I2C, SPI, GPIO pins, CC1101, NFC, RFID, IR, BLE, USB)
"""
import json
import os
import re
import sys
from pathlib import Path

PACK_REPO = Path(os.environ.get("PACK_REPO", "/Users/masterx/Documents/mxstudios/unleashed-extra-pack"))
DIR = Path(__file__).resolve().parent
RAW_APPS = DIR / "raw-apps.json"
OUT_FILE = DIR / "usage-signals.json"

PIN_MAP = {
    "gpio_ext_pa7": "A7 (pin 2)",
    "gpio_ext_pa6": "A6 (pin 3)",
    "gpio_ext_pa4": "A4 (pin 4)",
    "gpio_ext_pb3": "B3 (pin 5)",
    "gpio_ext_pb2": "B2 (pin 6)",
    "gpio_ext_pc3": "C3 (pin 7)",
    "gpio_ext_pc1": "C1 (pin 15)",
    "gpio_ext_pc0": "C0 (pin 16)",
    "gpio_usart_tx": "TX (pin 13)",
    "gpio_usart_rx": "RX (pin 14)",
    "gpio_swclk": "SWC (pin 10)",
    "gpio_swdio": "SIO (pin 12)",
}


def read_local_readme(app_dir: Path) -> str:
    for name in (".catalog/README.md", "README.md", "readme.md", "ReadMe.md"):
        p = app_dir / name
        if p.exists() and p.is_file():
            txt = p.read_text(encoding="utf-8", errors="replace").strip()
            if len(txt) >= 40:
                return txt[:6000]
    return ""


def scan_sources(app_dir: Path):
    menus = []
    paths = set()
    pins = set()
    buses = set()
    help_blobs = []
    exts = set()

    src_files = []
    for ext in ("*.c", "*.cpp", "*.h", "*.hpp"):
        src_files.extend(app_dir.rglob(ext))

    for sf in sorted(src_files)[:80]:
        try:
            txt = sf.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue

        # Menu / submenu items
        for m in re.finditer(r'(?:submenu_add_item|menu_add_item|variable_item_list_add)\s*\(\s*[^,]+,\s*"([^"\\]{2,45})"', txt):
            item = m.group(1).strip()
            if item and item not in menus and not item.startswith("%"):
                menus.append(item)

        # APP_DATA_PATH / EXT_PATH / /ext/ paths
        for m in re.finditer(r'(?:APP_DATA_PATH|EXT_PATH)\s*\(\s*"([^"]{1,80})"\s*\)', txt):
            paths.add(m.group(0))
        for m in re.finditer(r'"(/ext/[A-Za-z0-9_./-]{2,80})"', txt):
            paths.add(m.group(1))
        for m in re.finditer(r'"(\.(?:sub|ir|nfc|rfid|ibtn|bin|txt|fmf|wav|mp3|epub|pcap|json|csv|key|kl|iso|img|gpx|kml|c8|ch8|rom|conf|cfg))"', txt, re.I):
            exts.add(m.group(1).lower())

        # GPIO pins & buses
        for sym, label in PIN_MAP.items():
            if sym in txt:
                pins.add(label)
        if "FuriHalSerialIdUsart" in txt or "furi_hal_serial" in txt or "uart" in sf.name.lower():
            buses.add("UART (TX 13 / RX 14)")
        if "FuriHalSerialIdLpuart" in txt:
            buses.add("LPUART (C0 / C1)")
        if "furi_hal_i2c_handle_external" in txt:
            buses.add("I2C (C0 SCL / C1 SDA)")
        if "furi_hal_spi_bus_handle_external" in txt:
            buses.add("SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)")
        if "furi_hal_power_enable_otg" in txt:
            buses.add("5V GPIO (pin 1)")

        # Long multi-line help/about/wiring text literals
        for m in re.finditer(r'(?:widget_add_text_scroll_element|text_box_set_text)\s*\([^;]{0,120}?("[^;]{30,1200}?")', txt, re.S):
            blob = " ".join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1)))
            blob = blob.replace("\\n", "\n").replace("\\t", " ").strip()
            if len(blob) >= 35 and len(help_blobs) < 3:
                help_blobs.append(blob[:800])

    return {
        "menus": menus[:18],
        "paths": sorted(paths)[:8],
        "exts": sorted(exts)[:8],
        "pins": sorted(pins),
        "buses": sorted(buses),
        "help": help_blobs,
    }


def main():
    if not PACK_REPO.exists():
        print(f"ERROR: PACK_REPO not found: {PACK_REPO}", file=sys.stderr)
        sys.exit(1)

    apps = json.loads(RAW_APPS.read_text(encoding="utf-8"))
    out = {}
    stats = {"readme": 0, "menus": 0, "paths": 0, "hw": 0, "help": 0, "any": 0}

    for a in apps:
        app_dir = PACK_REPO / a["sourceDir"]
        readme = read_local_readme(app_dir)
        sig = scan_sources(app_dir)
        sig["readme"] = readme
        out[a["appid"]] = sig
        if readme:
            stats["readme"] += 1
        if sig["menus"]:
            stats["menus"] += 1
        if sig["paths"] or sig["exts"]:
            stats["paths"] += 1
        if sig["pins"] or sig["buses"]:
            stats["hw"] += 1
        if sig["help"]:
            stats["help"] += 1
        if readme or sig["menus"] or sig["paths"] or sig["exts"] or sig["pins"] or sig["buses"] or sig["help"]:
            stats["any"] += 1

    OUT_FILE.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Scanned {len(apps)} apps:", json.dumps(stats))


if __name__ == "__main__":
    main()
