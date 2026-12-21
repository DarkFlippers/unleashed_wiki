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

![[BME280] Vario screenshot on Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Author** | xumbax |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a BME280 or BMP280 over I2C (auto-detects `0x76`/`0x77`): `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Open `Apps → GPIO → Sensors → [BME280] Vario` to view altitude, Kalman-filtered vertical speed (`±5 m/s` bar & ~228 s graph), temperature, and pressure.
- On the main screen, press `Up` to toggle audio (`M` = muted), `Down` to toggle constant backlight, `OK` for the menu, and `Back` to exit.
- Use `Correct Alt.` in the menu (`Up`/`Down` ±10 m, `OK` to apply); `/ext/VarioLog.csv` logs every 30 s and resets on each launch.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xumbax/flipper-vario)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← All Pack Apps](/apps/pack/)
