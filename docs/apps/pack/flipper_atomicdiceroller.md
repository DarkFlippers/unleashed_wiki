---
title: "[J305] Atomic Dice Roller"
description: "Hardware true random dice roller powered by radiation pulses from an external J305 Geiger tube module."
pack: extra
category: "GPIO"
appid: "flipper_atomicdiceroller"
lastUpdated: false
original: ["https://github.com/Ka3u6y6a/flipper-zero-dice", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller"]
---
# [J305] Atomic Dice Roller

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_atomicdiceroller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Hardware true random dice roller powered by radiation pulses from an external J305 Geiger tube module.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/flipper_atomicdiceroller.fap` |
| **Author** | Ka3u6y6a |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/dice_app) |

## How to use

- Connect an external J305 Geiger tube module to `5V` (pin 1), `GND`, and signal pin `A7` (pin 2).
- Open `Apps → GPIO → [J305] Atomic Dice Roller` to roll true random dice driven by incoming radiation pulses.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/Ka3u6y6a/flipper-zero-dice)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/dice_app)
- [← All Pack Apps](/apps/pack/)
