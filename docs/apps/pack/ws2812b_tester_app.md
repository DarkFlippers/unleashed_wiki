---
title: "[WS2812B] LED Tester"
description: "WS2812B LED Tester App. This is intended to test that WS2812B LEDs are functioning correctly."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

WS2812B LED Tester App. This is intended to test that WS2812B LEDs are functioning correctly.

![[WS2812B] LED Tester screenshot on Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Author** | jamisonderek |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## How to use

- Connect the WS2812B data line to a supported GPIO pin (`A4`, `A6`, `A7`, `B2`, `B3`, or `C3`); respect power limits (3V3 max 1200mA, 5V pin 1 max 1000mA).
- Open `Apps → GPIO → Testers → [WS2812B] LED Tester` and select `Test WS2812B`.
- Set `LED Pin`, `LED Count`, `LED Pattern`, `LED Brightness`, and enable `+5V pin` only when powering LEDs from pin 1.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← All Pack Apps](/apps/pack/)
