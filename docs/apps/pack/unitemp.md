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

- Connect a supported digital sensor (DHT11/22, DS18B20, BMP280, HTU21x, etc.) via I2C, SPI, 1-Wire, or a configurable GPIO pin.
- Open `Apps → GPIO → Sensors → Temp sensors reader`, pick `Add a new sensor`, set `Model`, `Name`, and pin or `I2C address`, then `Save`.
- Change temperature and pressure units in `Settings`; sensor definitions are saved to `/ext/unitemp/sensors.cfg`.

## Pack notes

DHT11/22, DS18B20, BMP280, HTU21x and more.

## How to get it

Preinstalled in the default Unleashed build and the e build. To install separately, download the Base pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/quen0n/unitemp-flipperzero)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/unitemp)
- [← All Pack Apps](/apps/pack/)
