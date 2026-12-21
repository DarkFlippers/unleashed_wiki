---
title: "Varta"
description: "Application for working with Varta-M keys and readers."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Application for working with Varta-M keys and readers.

![Varta screenshot on Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | RFID |
| **SD path** | `/ext/apps/RFID/varta.fap` |
| **Author** | mishamyte |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → RFID → Varta` and select `Read` with a Varta-M (`АКД-2020М`) fob on the Flipper's back to check its ID and hidden anti-copy marker.
- Read reports `Genuine key`, `Unprotected clone` (plain EM4100 copy that will not open doors), `Not a Varta key`, or `Not an EM4100`.
- Use `Add Manually` to rebuild a complete working key using only the ID number printed on a fob.
- Run `Emulate` to open compatible intercoms, `Info` to inspect fields, or `Save T5577 Dump` to write a `.rfid` dump to `/ext/lfrfid`.

## Pack notes

Read, identify and emulate Варта-М (Varta-M) intercom keys, rebuild a working key from the number on the fob, and check what a reader asks for.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/DarkFlippers/varta)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← All Pack Apps](/apps/pack/)
