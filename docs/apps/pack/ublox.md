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

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `GPS` |
| **SD path** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Author** | liamur |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/ublox) |

## How to use

- Open `Apps → GPIO → GPS → u-blox GPS` and check `Wiring` to connect a u-blox GPS module to I2C (`C0` SCL / `C1` SDA).
- Select `Data Display` for live telemetry, `Sync Time to GPS` to update Flipper's clock, or tune `Refresh Rate`, `Display Mode`, `Platform Model`, and `Odo Mode`.
- Logged GPS tracks are saved in `.kml` format.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/liamhays/ublox)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ublox)
- [← All Pack Apps](/apps/pack/)
