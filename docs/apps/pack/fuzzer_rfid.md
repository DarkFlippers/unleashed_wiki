---
title: "RFID Fuzzer"
description: "Fuzzer for lfrfid readers."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Fuzzer for lfrfid readers.

![RFID Fuzzer screenshot on Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | RFID |
| **SD path** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Author** | gid9798 xMasterX |
| **Version** | `1.8` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → RFID → RFID Fuzzer`; pick a `125 kHz` protocol (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Choose `Default Values`, `Load UIDs from file` (`.txt` in `/ext/rfidfuzzer`), `Load file` (FlipperFormat key byte iteration), or `BFCustomer ID` (single-byte brute-force).
- Tune Time Delay (`TD`) and Emulation Time (`EmT`) across `0.00`–`8.00s` (short press `±0.01s`, long press `±0.10s`); drives RFID hardware directly, so very low timings may stop readers from detecting the field.

## Pack notes

original by Ganapati & xMasterX.

## Detailed guide

- [Read the full wiki guide for this app](/rfid/fuzzer)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fuzzer_rfid)
- [← All Pack Apps](/apps/pack/)
