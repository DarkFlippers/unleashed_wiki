---
title: "Temp sensors reader"
description: "Universal temperature sensors reader."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Universal temperature sensors reader.

![Temp sensors reader screenshot on Flipper Zero](/pack/screens/unitemp.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Author** | Quenon |
| **Version** | `2.2` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/unitemp) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire sensors to `3V3` (`pin 9`) & `GND` (`8`/`11`/`18`): Single/1-Wire `Data` to GPIO (`pin 17` `1W` preferred); SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` GPIO; or I2C.
- Open `Apps → GPIO → Sensors → Temp sensors reader`, choose `Add a new sensor`, configure `Model`, `Name`, and pin or `I2C address`, then `Save`.
- Read live temperature, humidity, pressure, CO2, heat index, dew point, and environmental quality indicators.
- Switch units (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) in `Settings`; saved sensors are stored in `/ext/unitemp/sensors.cfg`.

## Pack notes

DHT11/22, DS18B20, BMP280, HTU21x and more.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/quen0n/unitemp-flipperzero)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/unitemp)
- [← All Pack Apps](/apps/pack/)
