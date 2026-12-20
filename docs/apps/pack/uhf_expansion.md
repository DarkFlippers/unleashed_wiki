---
title: "UHF Expansion"
description: "UHF RFID inventory reader over GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

UHF RFID inventory reader over GPIO UART.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `UHF` |
| **SD path** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Author** | MTools Tec |
| **Version** | `1.9` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/uhf_expansion) |

## How to use

- Attach an MTools UHF expansion board to Flipper UART (`TX` 13 / `RX` 14) plus control pins `A7` (pin 2) and `C0` (pin 16).
- Open `Apps → GPIO → UHF → UHF Expansion` to run inventory scans, filter EPCs, read/write tag memory, and set region presets (FCC, ETSI, CHN, custom).
- Saved tag libraries are stored under `/ext/apps_data/uhf_expansion/`.

## Pack notes

UHF RFID inventory, tag memory read/write, EPC filtering, region/frequency presets (FCC, ETSI, CHN, custom) and saved-tag library for the MTools UHF expansion board.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/mtoolstec/fz-uhf-expansion)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/uhf_expansion)
- [← All Pack Apps](/apps/pack/)
