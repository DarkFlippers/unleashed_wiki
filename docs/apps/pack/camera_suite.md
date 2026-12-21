---
title: "[ESP32] Camera Suite"
description: "A camera suite application for the Flipper Zero ESP32-CAM module."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

A camera suite application for the Flipper Zero ESP32-CAM module.

![[ESP32] Camera Suite screenshot on Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Author** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Version** | `1.9` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/camera_suite) |

## How to use

- Attach an ESP32-CAM module over UART (`TX 13` / `RX 14`), then open `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Choose `Stream Camera to Screen` for live viewing, or open `Camera Settings` to adjust `Orientation`, `Dithering Type`, and `Flash`.
- Configure feedback in `Application Settings` or check `Camera Suite Guide`; captured `.bmp` photos save to `/ext/DCIM`.

## Detailed guide

- [Read the full wiki guide for this app](/gpio/esp32)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/camera_suite)
- [← All Pack Apps](/apps/pack/)
