---
title: "[TEA5767] FM Radio"
description: "Tune and control an external TEA5767 I2C FM radio receiver module from the Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Tune and control an external TEA5767 I2C FM radio receiver module from the Flipper Zero.

![[TEA5767] FM Radio screenshot on Flipper Zero](/pack/screens/fmradio_controller.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Author** | coolshrimp |
| **Version** | `0.8` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/hangman) |

## How to use

- Connect an external TEA5767 FM radio module to Flipper I2C pins (`C0` SCL / `C1` SDA).
- Open `Apps → GPIO → [TEA5767] FM Radio`, adjust `Freq (MHz)` and `Volume` in `Config`, then select `Listen Now`.
- Use `Left`/`Right` to seek down/up, `Up`/`Down` to change presets, and `OK` to toggle mute.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/hangman)
- [← All Pack Apps](/apps/pack/)
