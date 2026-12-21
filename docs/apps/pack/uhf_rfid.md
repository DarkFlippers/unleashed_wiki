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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/frux-c/uhf_rfid" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Attach a YRM100 UHF module to Flipper UART (`TX` pin 13 / `RX` pin 14), `5V` (`pin 1`), and `A7` (`pin 2`).
- Open `Apps → GPIO → UHF → [YRM100] UHF RFID` and run single or multi-tag reads (list view) to inspect EPC, TID, USER, and unlocked RFU (bank 00) memory.
- Inspect `Saved` dumps, write EPC, USER, or optional RFU banks (TID cannot be written if locked), and configure `Baudrate`, `Power(DBM)`, `Region`, and Frequency Hopping.

## Pack notes

WIP -> (+Added icon by @xMasterX).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/frux-c/uhf_rfid)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/uhf_rfid)
- [← All Pack Apps](/apps/pack/)
