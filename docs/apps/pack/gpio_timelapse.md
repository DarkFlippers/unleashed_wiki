---
title: "[GPIO] Timelapse"
description: "Intervalometer and shutter-release controller for cameras wired to the Flipper Zero GPIO."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Intervalometer and shutter-release controller for cameras wired to the Flipper Zero GPIO.

![[GPIO] Timelapse screenshot on Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Author** | Aurelius Rosenbaum |
| **Version** | `1.2` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## How to use

- Wire a 3-pin camera shutter release (via optocouplers such as EL817C) to Flipper GPIO, then open `Apps → GPIO → [GPIO] Timelapse`.
- Set interval with `Up`/`Down` and frame count with `Left`/`Right` (`0` infinite, `-1` `BULB`; hold arrows for ±10 steps).
- Press `OK` to start/pause (3-second delay), long-press `OK` for backlight, `Back` to reset, and long-press `Back` to exit.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/gpio_timelapse)
- [← All Pack Apps](/apps/pack/)
