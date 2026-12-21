---
title: "SSD1306 Test"
description: "Diagnostic tool for SSD1306 I2C OLED displays (128x64, yellow-bar and mono variants)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Diagnostic tool for SSD1306 I2C OLED displays (128x64, yellow-bar and mono variants).

![SSD1306 Test screenshot on Flipper Zero](/pack/screens/ssd1306_test.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Displays` |
| **SD path** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Author** | martin bogomolni |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/ssd1306_test) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire the SSD1306 OLED: `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (keep I2C lines 3.3V-tolerant).
- Open `Apps → GPIO → Displays → SSD1306 Test` to auto-detect the I2C address and run diagnostics or the live Clock + Status Board.
- Test pixels and layout with patterns (white/black, checkerboard, lines, border, color zone, page fill, gradient, shapes/text) and 8-speed hardware scroll.
- Adjust contrast (`0`–`255`), invert/flip/power commands, or toggle mono vs yellow-bar mode; state saves under `/ext/apps_data/ssd1306_test`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/martinbogo/ssd1306_test)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ssd1306_test)
- [← All Pack Apps](/apps/pack/)
