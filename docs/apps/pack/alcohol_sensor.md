---
title: "MQ-3 Alcometer"
description: "Breathalyzer using MQ-3 sensor with dynamic zero calibration and intoxication level scale."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Breathalyzer using MQ-3 sensor with dynamic zero calibration and intoxication level scale.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Author** | Serjantlk |
| **Version** | `1.0.0` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an external MQ-3 alcohol sensor module to Flipper 5V (pin 1), GND, and GPIO (`A7` pin 2 / `C3` pin 7).
- Open `Apps → GPIO → Sensors → MQ-3 Alcometer`, let dynamic zero calibration settle, and test breath readings against the scale.
- Readings are logged to `/ext/apps_data/alcohol_sensor/measuring.log`.

## Pack notes

Breathalyzer, works with external MQ-3 alcohol sensor module.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/serjantlk/MQ-3-Alcometer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← All Pack Apps](/apps/pack/)
