---
title: "LIDAR Emulator"
description: "Emit infrared pulse patterns emulating LIDAR / laser speed gun signals via the IR transmitter."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Emit infrared pulse patterns emulating LIDAR / laser speed gun signals via the IR transmitter.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Author** | regaly |
| **Version** | `0.3` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/lidar_emulator) |

## How to use

- Open `Apps → Infrared → LIDAR Emulator` and choose a pattern under `Predefined GUNs`.
- Open `Settings` to select `IR Output` (built-in IR LED or external GPIO `A7`, pin 2) and toggle `5V on GPIO`.
- Aim the IR transmitter at your test target and press `OK` to emit pulses.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/regaly/flipperzero-lidar_emulator)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/lidar_emulator)
- [← All Pack Apps](/apps/pack/)
