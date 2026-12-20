---
title: "[J305] Geiger Counter"
description: "Works with J305 Geiger tube on external board."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Works with J305 Geiger tube on external board.

![[J305] Geiger Counter screenshot on Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Author** | @nmrr |
| **Version** | `1.5` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/flipper_geiger) |

## How to use

- Connect an external J305 Geiger counter board to `5V` (pin 1), `GND`, and pulse input `A7` (pin 2).
- Open `Apps → GPIO → Sensors → [J305] Geiger Counter` to view live counts; timestamped logs save as `/ext/geiger-*.csv`.

## Pack notes

works with external module!

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/nmrr/flipperzero-geigercounter)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipper_geiger)
- [← All Pack Apps](/apps/pack/)
