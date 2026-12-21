---
title: "Weather Station"
description: "Receive weather data from a wide range of supported Sub-1GHz remote sensor."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Receive weather data from a wide range of supported Sub-1GHz remote sensor.

![Weather Station screenshot on Flipper Zero](/pack/screens/weather_station.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Version** | `2.2` |
| **Official Catalog** | [Official (OFW)](https://lab.flipper.net/apps/weather_station) |

## How to use

- Open `Apps → Sub-GHz → Sensors → Weather Station` and choose `Read Weather Station` to receive nearby Sub-GHz weather sensors.
- Adjust `Frequency`, `Hopping`, and `Modulation` (internal or external CC1101), or use `Lock Keyboard` during unattended listening.
- Pick `Read RAW File` to decode weather packets from a saved `.sub` RAW capture in `/ext/subghz`.

## Pack notes

added External Radio Support, + Read RAW File (decode sensors from a saved Sub-GHz RAW recording) by @Lechnio.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/weather_station)
- [← All Pack Apps](/apps/pack/)
