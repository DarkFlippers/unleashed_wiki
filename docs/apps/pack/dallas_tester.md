---
title: "Dallas Tester"
description: "Read-only tester for Dallas iButton keys/blanks: measures the 1-Wire presence-detect low time (tPDL) with the DWT cycle counter, with range/jitter, tPDH and the family code. Never writes to the key."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Read-only tester for Dallas iButton keys/blanks: measures the 1-Wire presence-detect low time (tPDL) with the DWT cycle counter, with range/jitter, tPDH and the family code. Never writes to the key.

![Dallas Tester screenshot on Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | iButton |
| **SD path** | `/ext/apps/iButton/dallas_tester.fap` |
| **Author** | mishamyte |
| **Version** | `0.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/DarkFlippers/flipper-dallas-tester" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → iButton → Dallas Tester`, select `Test` (read-only bench meter; never writes), and hold a DS1990A/RW1990/TM1990 key or blank to the Flipper iButton contacts.
- Verify `FAM` (`01` for DS1990), `CRC ok`, median `tPDL` (`~100–160 µs` is healthy; clones around `80–90 µs` fail strict intercoms like Vizit), `lo`-`hi` range, and `sdN` jitter (`sd0`–`sd2` is steady).
- Also reports median `tPDH` delay and `n=N` valid pulses out of 24 resets per batch.
- A single green LED blink confirms key detection; `Bus low / Check contacts` indicates a shorted or stuck 1-Wire bus.

## Pack notes

Read-only tPDL & family-code bench meter for iButton / Dallas keys & blanks (DS1990A, RW1990, TM1990 …).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← All Pack Apps](/apps/pack/)
