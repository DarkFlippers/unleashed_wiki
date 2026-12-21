---
title: "[MH-Z19] CO2 sensor"
description: "Read real-time CO2 concentration in ppm from an MH-Z19 / MH-Z19B infrared gas sensor over UART."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Read real-time CO2 concentration in ppm from an MH-Z19 / MH-Z19B infrared gas sensor over UART.

![[MH-Z19] CO2 sensor screenshot on Flipper Zero](/pack/screens/mh_z19.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Author** | meshchaninov |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/mh_z19) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/meshchaninov/flipper-zero-mh-z19" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire an MH-Z19 or MH-Z19B CO2 sensor to Flipper GPIO: `5V` (pin 1) → `5V`, `GND` (pin 8) → `GND`, and `A6` (pin 3) → `PWM`.
- Open `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor` to read real-time CO2 concentration in ppm on screen.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/mh_z19)
- [← All Pack Apps](/apps/pack/)
