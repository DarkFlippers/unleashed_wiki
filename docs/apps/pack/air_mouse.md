---
title: "[BMI/LSM] Air Mouse"
description: "Control a computer mouse cursor by tilting the Flipper Zero using an external BMI160 or LSM6DS3 IMU sensor over GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Control a computer mouse cursor by tilting the Flipper Zero using an external BMI160 or LSM6DS3 IMU sensor over GPIO.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `VGM` |
| **SD path** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Author** | ginkage |
| **Version** | `1.4` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/air_mouse) |

## How to use

- Wire an external BMI160 or LSM6DS3 IMU sensor to I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`), then open `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Run `Calibration` first (saved to `/ext/apps_data/air_mouse/calibration.data`), then select `Bluetooth` or `USB` to steer the cursor by tilting.
- Use `Clear Bluetooth Pairings` when pairing with a new host.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/ginkage/FlippAirMouse/)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/air_mouse)
- [← All Pack Apps](/apps/pack/)
