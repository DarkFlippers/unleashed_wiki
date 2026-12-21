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

![Scope screenshot on Flipper Zero](/pack/screens/flipperscope.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect the input signal (`0V` to `2.5V` max) to pin 16 (`PC0`) and ground to pin 18 (`GND`).
- Open `Apps → GPIO → Testers → Scope`, configure `Time period`, `Scale`, `FFT window`, and `Measurement` under `Setup`, then select `Run`.
- Press `OK` to pause/unpause the live trace; measures frequency (Hz), min/max/`Vpp` voltage, and runs FFT spectrum analysis.
- Saved `.dat` captures store raw little-endian 16-bit unsigned (`<H`) ADC samples convertible via `(raw / 2500) * 2.5 V`.

## Pack notes

Fixed furi_bus issues by @xMasterX.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/anfractuosity/flipperscope)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipperscope)
- [← All Pack Apps](/apps/pack/)
