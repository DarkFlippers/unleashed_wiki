---
title: "[BME280] Vario"
description: "Variometer for paragliding and hiking using BME280 pressure sensor."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variometer for paragliding and hiking using BME280 pressure sensor.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Author** | xumbax |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect a BME280 pressure sensor over I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Open `Apps → GPIO → Sensors → [BME280] Vario` to monitor climb/sink rate and altitude; session logs save to `/ext/VarioLog.csv`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/xumbax/flipper-vario)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← All Pack Apps](/apps/pack/)
