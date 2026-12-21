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

![UHF Expansion screenshot on Flipper Zero](/pack/screens/uhf_expansion.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire the MTools UHF expansion over USART (115200 baud): `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→active-low `RST`, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Open `Apps → GPIO → UHF → UHF Expansion` for `Inventory Scan` (including no-EPC tags via TID), `TID Decoder`, `EPC Fuzzing`, and `EPC ASCII` (12-char 96-bit EPC editor).
- Use `EPC Filter` to beep/show case-insensitive ASCII matches (`Back` edits filter, `Right` toggles list-only view) and selectively read/write EPC, TID, or User banks.
- Configure region presets (`FCC`, `ETSI`, `CHN`, custom) and `0`–`20 dBm` RF power; saved tag libraries live in `/ext/apps_data/uhf_expansion/`.

## Pack notes

UHF RFID inventory, tag memory read/write, EPC filtering, region/frequency presets (FCC, ETSI, CHN, custom) and saved-tag library for the MTools UHF expansion board.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/mtoolstec/fz-uhf-expansion)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/uhf_expansion)
- [← All Pack Apps](/apps/pack/)
