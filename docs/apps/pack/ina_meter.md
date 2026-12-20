---
title: "[INA2xx] INA Meter"
description: "Application for reading TI INAxxx sensors."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Application for reading TI INAxxx sensors.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Author** | cepetr |
| **Version** | `0.8` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/ina_meter) |

## How to use

- Open `Apps → GPIO → Sensors → [INA2xx] INA Meter` and check `Wiring info` to connect your TI INA2xx sensor via I2C (`C0` SCL / `C1` SDA).
- Configure `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision`, and `Averaging` (saved in `/ext/apps_data/ina_meter/config.ini`).
- Monitor live voltage, current, and power measurements on screen.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/cepetr/flipper-tina)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ina_meter)
- [← All Pack Apps](/apps/pack/)
