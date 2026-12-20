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

- Open `Apps → Tools → Flipper Wedge`, enter `Settings`, and pick `Output:` (USB or Bluetooth via `Pair Bluetooth...`) plus `KB Layout:`.
- Select one of the 5 scan modes (`Start Mode:`) and tap an NFC or RFID tag to type its UID or NDEF text record as HID keyboard input.
- Adjust `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:`, and `Log to SD:` (logs save to `/ext/apps_data/flipper_wedge/scan_log.txt`; layouts in `layouts/`).

## Pack notes

Read NFC/RFID tags and type UIDs as HID keyboard via USB or BT.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/DangerousThings/flipper-wedge)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipper_wedge)
- [← All Pack Apps](/apps/pack/)
