---
title: "u-blox GPS"
description: "App to display and log data from u-blox GPS modules over I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

App to display and log data from u-blox GPS modules over I2C.

![u-blox GPS screenshot on Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `GPS` |
| **SD path** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Author** | liamur |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/ublox) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a UBX v15+ u-blox GPS (e.g., SAM-M8Q, NEO-M9N, MAX-M10S) over I2C: `3V3` (Red), `GND` (Black), `C1` `SDA` (Blue), and `C0` `SCL` (Yellow).
- Open `Apps → GPIO → GPS → u-blox GPS` and select `Data Display` for live telemetry (`Handheld` full readout or large-font `Car` view, using Flipper metric/imperial units).
- Press `Right` on the data screen to toggle `.kml` track logging, or use `Sync Time to GPS` from the menu to set the Flipper clock.
- Tune `Refresh Rate`, `Display Mode`, `Platform Model`, and `Odo Mode` in-app (check `Wiring` anytime for pinouts).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/liamhays/ublox)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ublox)
- [← All Pack Apps](/apps/pack/)
