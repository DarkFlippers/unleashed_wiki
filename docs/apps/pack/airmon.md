---
title: "[PMSx003] Airmon"
description: "Plantower PMSx003 sensor reader."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Plantower PMSx003 sensor reader.

![[PMSx003] Airmon screenshot on Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Author** | 3cky |
| **Version** | `1.4` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/airmon) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a Plantower `PMS5003`/`PMS7003`/`PMS9003` sensor: Flipper pin 1 (`5V`) → sensor pin 1 (`5V`), pin 11 (`GND`) → pin 2 (`GND`), pin 13 (`TX`) → pin 4 (`RX`), pin 14 (`RX`) → pin 5 (`TX`).
- Open `Apps → GPIO → Sensors → [PMSx003] Airmon` to enable 5V GPIO power and monitor live PM1.0/PM2.5/PM10 concentrations and calculated AQI.
- Press `Left`/`Right` to switch between PM and AQI display modes; the Flipper LED blinks on each reading in a color matching the current AQI.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/3cky/flipperzero-airmon)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/airmon)
- [← All Pack Apps](/apps/pack/)
