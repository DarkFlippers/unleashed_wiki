---
title: "KyberWrite"
description: "Program EM4x05 tubes as Disney Galaxy's Edge kyber crystals."
pack: extra
category: "RFID"
appid: "kyberwrite"
lastUpdated: false
original: ["https://github.com/spandox2/KyberWrite", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/kyberwrite"]
---
# KyberWrite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/kyberwrite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Program EM4x05 tubes as Disney Galaxy's Edge kyber crystals.

![KyberWrite screenshot on Flipper Zero](/pack/screens/kyberwrite.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | RFID |
| **SD path** | `/ext/apps/RFID/kyberwrite.fap` |
| **Author** | Spandox |
| **Version** | `0.1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/spandox2/KyberWrite" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → RFID → KyberWrite` to program blank `EM4x05` RFID tubes (including `FDX-B` animal chips) as Disney Galaxy's Edge kyber crystals.
- Hold the tube flat against the back of the Flipper centered over the top teardrop-shaped `125 kHz` RFID coil, and keep it completely still during writes to prevent block-write failures.
- Choose `Full Init (new chip)` on blank chips (writes all 13 blocks), `Quick Change (color)` on formatted crystals (writes address 6 only), or `Read Crystal` to inspect.

## Pack notes

Read/write Disney Galaxy's Edge lightsaber kyber crystals (EM4x05).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/spandox2/KyberWrite)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/kyberwrite)
- [← All Pack Apps](/apps/pack/)
