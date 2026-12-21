---
title: "Sub-GHz WarDriving"
description: "Collect and autosave subghz signals with GPS (NMEA-UART) module, based on features from Momentum FW (by @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Collect and autosave subghz signals with GPS (NMEA-UART) module, based on features from Momentum FW (by @WillyJL).

![Sub-GHz WarDriving screenshot on Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Author** | Dmitry422 |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an NMEA GPS module over UART (`TX 13` / `RX 14` or LPUART `C0`/`C1`), then open `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Configure `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency`, and `Modulation` (plus `Bin RAW` or `Remove Duplicates`).
- Run scanning to auto-save geo-tagged Sub-GHz captures into `/ext/subghz/wardriving`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Dmitry422/subghz_wardriving)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← All Pack Apps](/apps/pack/)
