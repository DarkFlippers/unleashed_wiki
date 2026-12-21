---
title: "iButton Fuzzer"
description: "Fuzzer for ibutton readers."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Fuzzer for ibutton readers.

![iButton Fuzzer screenshot on Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | iButton |
| **SD path** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Author** | gid9798 xMasterX |
| **Version** | `1.8` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → iButton → iButton Fuzzer` and pick a protocol (`DS1990` Dallas, `Metakom`, or `Cyfral`).
- Select an attack mode: `Default Values` (built-in list), `Load UIDs from file` (custom `.txt` in `/ext/ibtnfuzzer`), `Load file` (FlipperFormat key byte iteration), or `BFCustomer ID` (single-byte brute-force).
- Adjust Time Delay (`TD`) and Emulation Time (`EmT`) from `0.00` to `8.00s` (short press `±0.01s`, long press `±0.10s`; `0.00` uses minimum non-zero delay) while touching contacts to your reader.

## Pack notes

original by xMasterX.

## Detailed guide

- [Read the full wiki guide for this app](/ibutton/fuzzer)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← All Pack Apps](/apps/pack/)
