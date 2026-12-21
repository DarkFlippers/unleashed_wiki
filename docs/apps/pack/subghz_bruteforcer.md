---
title: "Sub-GHz Bruteforcer"
description: "SubGhz BruteForcer from Unleashed Firmware."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

SubGhz BruteForcer from Unleashed Firmware.

![Sub-GHz Bruteforcer screenshot on Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Author** | @derskythe & xMasterX |
| **Version** | `4.3` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Sub-GHz Bruteforcer`, pick a protocol/frequency with `Up`/`Down` (defaults to CAME 12-bit 433 MHz), and press `OK` to start.
- Adjust probe repetitions with `Left`/`Right` (default 3 per code; higher counts help stubborn receivers but slow the sweep).
- Supports CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear, and UNILARM (DIP combinations), plus `TimeDelay`, `Repeats`, `Te`, `PT2262Code`, and `Show Extra`.
- Save matched codes as `.sub` files in `/ext/subghz`; press `Back` to exit.

## Pack notes

original by Ganapati & xMasterX.

## Detailed guide

- [Read the full wiki guide for this app](/subghz/bruteforce)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/derskythe/flipperzero-subbrute)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← All Pack Apps](/apps/pack/)
