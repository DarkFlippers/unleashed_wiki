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

![MQ-3 Alcometer screenshot on Flipper Zero](/pack/screens/alcohol_sensor.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire an MQ-3 module: `VCC` → pin 1 (`5V`), `GND` → pin 8 (`GND`), `HEATER` → `A7` (pin 2), `AOUT` → `C3` (pin 7, ADC; use a voltage divider so `AOUT` never exceeds `2.048V`).
- Open `Apps → GPIO → Sensors → MQ-3 Alcometer`, press `OK` for the 30-second warmup with auto zero calibration, then press `OK` again and blow during the 10-second measurement.
- Results show peak concentration, 5-level intoxication scale (`Sober` to `Critical`), and estimated sober time; the heater auto-shuts off after 60s idle.
- Controls: `OK` starts a new test, `Back` returns/exits, `Left` opens the measurement log (`Up`/`Down` scroll, `OK` clears with confirmation).
- Measurements append to `/ext/apps_data/alcohol_sensor/measuring.log` as `DD.MM.YY HH:MM - X.XXX mg/l`.

## Pack notes

Breathalyzer, works with external MQ-3 alcohol sensor module.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/serjantlk/MQ-3-Alcometer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← All Pack Apps](/apps/pack/)
