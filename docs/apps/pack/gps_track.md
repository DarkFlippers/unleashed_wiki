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

![GPS Track screenshot on Flipper Zero](/pack/screens/gps_track.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an NMEA 0183 GPS module to Flipper GPIO: `VCC` → pin `9` (`3.3V`), `GND` → pin `11`, GPS `TX` → pin `14` (`RX`), and optional GPS `RX` → pin `13` (`TX`).
- Open `Apps → GPIO → GPS → GPS Track` to view coordinates, speed, course, altitude, satellites, and local time; LED flashes red (no signal), blue (signal, no fix), or green (fix).
- Use `Breadcrumbs (CRUMBS)` to auto-log points (1 min after fix, then every 10 min / ≥50 m) and backtrack via arrow + LED (green <15°, yellow/cyan 15–45°, magenta/blue 45–90°, red >90°).
- Supports area measurement (up to 30 adaptive vertices in v2.0) or NMEA dump diagnostics (v1.0); data saves under `/ext/apps_data`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xumbax/GPS-Track)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← All Pack Apps](/apps/pack/)
