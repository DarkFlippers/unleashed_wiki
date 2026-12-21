---
title: "Flashlight"
description: "Enables 3.3v on pin 7/C3 when you press Ok and leaves it on when you exit app."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Enables 3.3v on pin 7/C3 when you press Ok and leaves it on when you exit app.

![Flashlight screenshot on Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/flashlight.fap` |
| **Author** | @xMasterX |
| **Version** | `1.3` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/flashlight) |

## How to use

- Wire an external LED between Flipper pin 7 (`C3`) for `+` and a `GND` pin.
- Open `Apps → GPIO → Flashlight` and press `OK` to output 3.3V on pin 7 (`C3`); power remains enabled after exiting the app.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xMasterX/flipper-flashlight)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flashlight)
- [← All Pack Apps](/apps/pack/)
