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

![[INA2xx] INA Meter screenshot on Flipper Zero](/pack/screens/ina_meter.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a TI `INA219`, `INA226`, or `INA228` I2C sensor to `C0` (`SCL`, pin 16) and `C1` (`SDA`, pin 15) (check `Wiring info` in-app).
- Open `Apps → GPIO → Sensors → [INA2xx] INA Meter`; press `Left` for setup (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` in `/ext/apps_data/ina_meter/config.ini`) and `Back` for gauge.
- Long-press `Down` on the gauge screen to toggle quickly between two shunt resistor values without re-entering settings.
- Choose `Low`/`Medium`/`High`/`Max` precision presets (`Averaging` `256`/`1024` on INA226/INA228) and record timestamped CSV logs to `/ext/apps_data/ina_meter/logs/`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/cepetr/flipper-tina)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ina_meter)
- [← All Pack Apps](/apps/pack/)
