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

![LIDAR Emulator screenshot on Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Author** | regaly |
| **Version** | `0.3` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/lidar_emulator) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → LIDAR Emulator`, pick a pattern under `Predefined GUNs`, or open `Settings` to choose `IR Output` (internal IR LED or external GPIO `A7`, pin 2) and `5V on GPIO`.
- Aim at your test target and press and hold `OK` to transmit continuously (blue LED lights while active); press `Back` to exit.
- Designed to test LIDAR jammer responsiveness (cannot jam police LIDARs; internal IR minimum pulse is ~`2 µs` vs `10–30 ns` on real LIDAR guns).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/regaly/flipperzero-lidar_emulator)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/lidar_emulator)
- [← All Pack Apps](/apps/pack/)
