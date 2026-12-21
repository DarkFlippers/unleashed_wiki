---
title: "[SPI] Terminal"
description: "A Terminal Application for the SPI interface."
pack: extra
category: "GPIO"
appid: "flipper_spi_terminal"
lastUpdated: false
original: ["https://github.com/janwiesemann/flipper-spi-terminal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal"]
---
# [SPI] Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_spi_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

A Terminal Application for the SPI interface.

![[SPI] Terminal screenshot on Flipper Zero](/pack/screens/flipper_spi_terminal.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/flipper_spi_terminal.fap` |
| **Author** | Jan Wiesemann |
| **Version** | `0.4` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipper_spi_terminal) |

## How to use

- Connect your SPI target to Flipper GPIO: `A7` (MOSI), `A6` (MISO), `B3` (SCK), and `A4` (CS).
- Open `Apps → GPIO → [SPI] Terminal` to send and inspect SPI traffic; press `OK` to view on-screen help.
- Last-used terminal settings are saved automatically under `/ext/apps_data/flipper_spi_terminal`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/janwiesemann/flipper-spi-terminal)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipper_spi_terminal)
- [← All Pack Apps](/apps/pack/)
