---
title: "FlipIRFreq"
description: "Transmit IR in carrier or low-frequency pulse modes with burst or continuous output."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Transmit IR in carrier or low-frequency pulse modes with burst or continuous output.

![FlipIRFreq screenshot on Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Author** | jsammarco |
| **Version** | `0.2` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → FlipIRFreq` and set `Signal Type` to `CARR` (`10 kHz`–`1 MHz`) or `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Tune `Frequency` via `Left`/`Right` (`CARR`: tap ±`100 Hz`, hold ±`1 kHz`; `PULSE`: tap ±`0.1 Hz`, hold ±`1.0 Hz`), `Duty Cycle` (`1%`–`99%`), and `Burst Time` (`1 ms`–`5000 ms` in `BURST` vs `CONT`).
- Select `IR Output` (`AUTO`, `INT`, or `EXT` on GPIO `PA7` pin 2) and activate `Transmit` (changes to `STOP` while broadcasting).
- Settings persist across launches in `/ext/apps_data/flipirfreq/flipirfreq.settings`.

## Pack notes

Send IR in carrier or low-frequency pulse modes with adjustable frequency, duty cycle, and output.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/jsammarco/FlipIRFreq)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← All Pack Apps](/apps/pack/)
