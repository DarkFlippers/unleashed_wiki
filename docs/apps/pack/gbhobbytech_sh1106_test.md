---
title: "SH1106 Test"
description: "Diagnostic tool for SH1106 128x64 I2C OLED displays."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Diagnostic tool for SH1106 128x64 I2C OLED displays.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Displays` |
| **SD path** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Author** | gbhobbytech |
| **Version** | `0.5` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## How to use

- Connect an SH1106 128x64 I2C OLED display to Flipper I2C pins (`C0` SCL / `C1` SDA).
- Open `Apps → GPIO → Displays → SH1106 Test` to run the I2C scanner, test patterns, FPS benchmark, clock/status board, and scrolling demos.
- Saved state is stored under `/ext/apps_data/gbhobbytech_sh1106_test`.

## Pack notes

SH1106 128x64 I2C OLED diagnostics - clock/status board, test patterns, I2C scanner, FPS benchmark and software scrolling (a port of SSD1306 Test by martin bogomolni).

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/gbhobbytech/ssd1306_test)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← All Pack Apps](/apps/pack/)
