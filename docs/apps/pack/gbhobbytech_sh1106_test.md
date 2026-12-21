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

![SH1106 Test screenshot on Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire an SH1106 128×64 I2C OLED to `GND` (pin 18), `3.3V` (pin 9), `SCL` `C0` (pin 16), and `SDA` `C1` (pin 15); keep I2C data lines at `3.3V` logic (avoid `5V` unless required for VCC only).
- Open `Apps → GPIO → Displays → SH1106 Test` to run the I2C scanner/auto-detect, FPS benchmark, Clock + Status Board (battery/date/device name, yellow-bar aware), and dead-pixel/grid/color-zone test patterns.
- Adjust contrast (`0`–`255`), invert, H/V flip, force-all-on, power, mono/yellow-bar mode, or 8-speed horizontal/diagonal hardware scroll; saves to `/ext/apps_data/gbhobbytech_sh1106_test`.

## Pack notes

SH1106 128x64 I2C OLED diagnostics - clock/status board, test patterns, I2C scanner, FPS benchmark and software scrolling (a port of SSD1306 Test by martin bogomolni).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/gbhobbytech/ssd1306_test)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← All Pack Apps](/apps/pack/)
