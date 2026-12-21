---
title: "Flipper Wedge"
description: "Read RFID/NFC tags and type their UIDs as HID keyboard input via USB or Bluetooth. Supports 5 scan modes and NDEF text records."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

Read RFID/NFC tags and type their UIDs as HID keyboard input via USB or Bluetooth. Supports 5 scan modes and NDEF text records.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Author** | Dangerous Things |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipper_wedge) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Flipper Wedge`, enter `Settings`, and choose `Output:` (USB HID, Bluetooth via `Pair Bluetooth...`, or simultaneous dual output) plus international `KB Layout:` (from `layouts/`).
- Pick one of 5 `Start Mode:` options (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID`, or `RFID + NFC`) and tap a tag to type its UID or NDEF text record.
- Supports `125 kHz` RFID (EM4100, HID Prox, Indala) and `13.56 MHz` NFC (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Type 2/4/5).
- Configure `Byte Delimiter:` (space, colon, dash, none), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), vibration level, and `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Pack notes

Read NFC/RFID tags and type UIDs as HID keyboard via USB or BT.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/DangerousThings/flipper-wedge)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipper_wedge)
- [← All Pack Apps](/apps/pack/)
