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

![[BMI/LSM] Air Mouse screenshot on Flipper Zero](/pack/screens/air_mouse.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a supported I2C IMU (`BMI160` at `0x69`, `LSM6DS3` at `0x6A`, or `LSM6DSO` at `0x6B`) to `C0` (`SCL`), `C1` (`SDA`), `3.3V`, and `GND`, then open `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Place the Flipper flat and motionless, run `Calibration` (2 seconds, saved to `/ext/apps_data/air_mouse/calibration.data`), then choose `USB` or `Bluetooth` (`Clear Bluetooth Pairings` to re-pair).
- Hold the Flipper with buttons facing the screen and wave it to move the cursor.
- Controls: `Up` left-clicks, `Down` right-clicks, `OK` middle-clicks, and `Left`/`Right` scroll.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/ginkage/FlippAirMouse/)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/air_mouse)
- [← All Pack Apps](/apps/pack/)
