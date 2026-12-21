---
title: "[NMEA] GPS"
description: "Works with GPS modules via UART, using NMEA protocol."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Works with GPS modules via UART, using NMEA protocol.

![[NMEA] GPS screenshot on Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `GPS` |
| **SD path** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Author** | @ezod & @xMasterX |
| **Version** | `1.5` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/gps_nmea) |

## How to use

- Wire an NMEA 0183 GPS module to `3.3V` (pin 9), `GND` (pin 11), `TX` (pin 13), and `RX` (pin 14), then open `Apps → GPIO → GPS → [NMEA] GPS`.
- Long-press `Up` to cycle baud rates (`4800`–`115200`, default `9600`) and long-press `Right` to toggle speed between knots and km/h.
- Press `OK` to toggle always-on backlight, and long-press `Back` to exit.

## Pack notes

works with module `NMEA 0183` via UART (13TX, 14RX, GND pins on Flipper).

## Detailed guide

- [Read the full wiki guide for this app](/gpio/gps)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/ezod/flipperzero-gps)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/gps_nmea)
- [← All Pack Apps](/apps/pack/)
