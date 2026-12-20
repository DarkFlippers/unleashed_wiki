---
title: "SD SPI"
description: "SD SPI Lock Management."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

SD SPI Lock Management.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Author** | Gl1tchub |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an external SD card breakout to Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Open `Apps → GPIO → SD SPI` and run `SD Init` or `SD Status` to check the attached card.
- Configure `Password` and run `SD Lock`, `SD Unlock`, or `SD Force Erase`; app data saves in `/ext/apps_data/sdspi`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← All Pack Apps](/apps/pack/)
