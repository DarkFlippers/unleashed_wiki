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

![SD SPI screenshot on Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Author** | Gl1tchub |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire an external SD breakout to Flipper SPI: `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Open `Apps → GPIO → SD SPI` and run `SD Init` whenever connecting a card; verify `R1` shows `NO ERROR` in `SD Status` before running CMD42 commands.
- Set `Password` and run `SD Lock` or `SD Unlock`; `SD Force Erase` clears an unknown password but permanently erases all card data.
- After first save, the password is stored in `/ext/apps_data/sdspi/pwd.txt`, which can be edited externally to use characters unavailable on the Flipper keyboard.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← All Pack Apps](/apps/pack/)
