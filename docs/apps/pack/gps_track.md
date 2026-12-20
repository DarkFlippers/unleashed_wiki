---
title: "GPS Track"
description: "GPS NMEA tracker with breadcrumb navigation."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

GPS NMEA tracker with breadcrumb navigation.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `GPS` |
| **SD path** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Author** | xumbax |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an external NMEA GPS receiver to Flipper UART (`TX` 13 / `RX` 14) and 5V (pin 1).
- Open `Apps → GPIO → GPS → GPS Track` to view live GPS fixes and follow breadcrumb navigation; data saves under `/ext/apps_data`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/xumbax/GPS-Track)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← All Pack Apps](/apps/pack/)
