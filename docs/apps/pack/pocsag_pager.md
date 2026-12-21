---
title: "POCSAG Pager"
description: "Receive and transmit POCSAG 512/1200/2400 messages on CC1101 supported frequencies."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Receive and transmit POCSAG 512/1200/2400 messages on CC1101 supported frequencies.

![POCSAG Pager screenshot on Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Author** | @xMasterX & @Shmuma |
| **Version** | `2.0` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/pocsag_pager) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → POCSAG Pager` to decode POCSAG `512`/`1200`/`2400` baud (2FSK, 9.5 kHz dev; default DAPNET `439.9875 MHz`) or adjust `Frequency` and `Hopping` (internal or external CC1101).
- To transmit, set `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity`, and `Text`, then select `>> Send Message <<`.
- Save or recall `.txt` presets in `/ext/apps_data/pocsag_pager/presets` via `Presets (SD)` and `[+] Save Current`.
- Add custom RX frequencies by creating `/ext/pocsag/settings.txt` with uncommented 9-digit lines like `Frequency: 433000000` (appended at the end of the frequency selector).

## Pack notes

Better decoder by htotoo.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xMasterX/flipper-pager)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/pocsag_pager)
- [← All Pack Apps](/apps/pack/)
