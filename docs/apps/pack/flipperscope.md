---
title: "Scope"
description: "Oscilloscope application - apply signal to pin 16/PC0, with a voltage ranging from 0V to 2.5V and ground to pin 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Oscilloscope application - apply signal to pin 16/PC0, with a voltage ranging from 0V to 2.5V and ground to pin 18/GND.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Author** | anfractuosity |
| **Version** | `0.4` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipperscope) |

## How to use

- Apply the input signal (0V to 2.5V max) to pin 16 (`PC0`) and connect ground to pin 18 (`GND`).
- Open `Apps → GPIO → Testers → Scope`, adjust `Time period`, `Scale`, `FFT window`, and `Measurement` under `Setup`, then choose `Run`.

## Pack notes

Fixed furi_bus issues by @xMasterX.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/anfractuosity/flipperscope)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipperscope)
- [← All Pack Apps](/apps/pack/)
