---
title: "SPI Mem Manager"
description: "Application for reading and writing 25-series SPI memory chips."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Application for reading and writing 25-series SPI memory chips.

![SPI Mem Manager screenshot on Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Version** | `1.5` |
| **Official Catalog** | [Official (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## How to use

- Open `Apps → GPIO → Programmers → SPI Mem Manager` and check `Wiring` to connect a 25-series flash chip via SPI (`A7`/`A6`/`B3`/`A4`).
- Run `Read` to save `.bin` dumps into `/ext/spimem`, or select `Erase` to clear the chip.
- Open `Saved` to `Write`, `Compare`, view `Info`, or `Delete` stored `.bin` files.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/spi_mem_manager)
- [← All Pack Apps](/apps/pack/)
