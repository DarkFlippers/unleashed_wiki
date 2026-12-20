---
title: "Camera"
description: "ESP32-CAM live feed and photo capture."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

ESP32-CAM live feed and photo capture.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Author** | Z4urce |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/bt_trigger) |

## How to use

- Connect an ESP32-CAM module to Flipper UART (`TX` 13 / `RX` 14).
- Open `Apps → GPIO → ESP32 → Camera` to view the live feed and capture photos.
- Captured `.bmp` images are saved to `/ext/DCIM`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/Z4urce/flipper-camera)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/bt_trigger)
- [← All Pack Apps](/apps/pack/)
