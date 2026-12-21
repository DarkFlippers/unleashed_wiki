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

![[J305] Atomic Dice Roller screenshot on Flipper Zero](/pack/screens/flipper_atomicdiceroller.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/flipper_atomicdiceroller.fap` |
| **Author** | Ka3u6y6a |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/dice_app) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Ka3u6y6a/flipper-zero-dice" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an external J305 Geiger tube module to `5V` (pin 1), `GND`, and signal pin `A7` (pin 2).
- Open `Apps → GPIO → [J305] Atomic Dice Roller` to roll true random dice driven by incoming radiation pulses.
- Supports `Coin`, `d4`, `d6`, `d8`, `d10`, `d12`, `d20`, and `d100` dice types.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Ka3u6y6a/flipper-zero-dice)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/dice_app)
- [← All Pack Apps](/apps/pack/)
