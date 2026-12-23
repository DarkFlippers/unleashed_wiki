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

- Open `Apps → Sub-GHz → Sub-GHz Bruteforcer`, pick a protocol/frequency with `Up`/`Down` (defaults to `CAME 12bit 433MHz`, or `BF existing dump` at the bottom to iterate 1–2 bytes of your own `.sub` file), adjust per-protocol repeats with `Left`/`Right`, and press `OK`.
- On the attack screen (while paused): `OK` starts/stops, `Left`/`Right` steps `-1`/`+1` (hold for `-50`/`+50`), `Down` resends the current code, short-press `Up` (`Save`) saves a `.sub` file to `/ext/subghz`, and **hold `Up`** opens the **Extra Settings** menu.
- In **Extra Settings** (hold `Up` while paused), change values with `Left`/`Right` and press `OK` on `Show Extra` to reveal all per-protocol options (saved automatically on `Back` to `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`):
- `TimeDelay` (`0`–`255` ms, default `6`): pause between transmitted codes (shorter is faster, longer helps slow receivers); `Repeats` (`1`–`100`): transmissions per code (synced with main-list `Left`/`Right`).
- `Te` (`100`–`600` µs, shown on protocols with `TE` like Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262, or loaded `.sub` files with `TE`): overrides base pulse timing for drifted oscillators; `PT2262Code` (PT2262 only: `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`): selects the button/open code appended after the 8 DIP switches.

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
