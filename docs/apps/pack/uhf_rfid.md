---
title: "[YRM100] UHF RFID"
description: "The app leverages the YRM100 module to enable UHF RFID functionality."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

The app leverages the YRM100 module to enable UHF RFID functionality.

![[YRM100] UHF RFID screenshot on Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `UHF` |
| **SD path** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Author** | @frux-c |
| **Version** | `1.0` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/uhf_rfid) |

## How to use

- Attach a YRM100 UHF RFID module to Flipper UART (`TX` 13 / `RX` 14), 5V (pin 1), and `A7` (pin 2).
- Open `Apps → GPIO → UHF → [YRM100] UHF RFID` and choose `Read Tag` or `Saved` to inspect EPC, TID, and USER banks.
- Use `Write` (`Write EPC`, `Write User`, etc.) and adjust `Baudrate`, `Power(DBM)`, and `Region` in module settings.

## Pack notes

WIP -> (+Added icon by @xMasterX).

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/frux-c/uhf_rfid)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/uhf_rfid)
- [← All Pack Apps](/apps/pack/)
