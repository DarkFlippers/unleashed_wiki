---
title: "ProtoPirate"
description: "Decode car key fob signals from Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "proto_pirate"
lastUpdated: false
original: ["https://github.com/RocketGod-git/ProtoPirate", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate"]
---
# ProtoPirate

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/proto_pirate.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Decode car key fob signals from Sub-GHz.

![ProtoPirate screenshot on Flipper Zero](/pack/screens/proto_pirate.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/proto_pirate.fap` |
| **Author** | RocketGod |
| **Version** | `4.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/RocketGod-git/ProtoPirate" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → ProtoPirate` and choose an AM or FM receiver preset matching your target automotive key fob (supports Chrysler, Fiat, Ford, Honda, Kia, Mazda, PSA, Renault, Subaru, Suzuki, VW, and more).
- Press the key fob button near the Flipper (internal or external CC1101) to decode and analyze rolling-code frames on 315 / 433.92 / 434.25 MHz.
- Signal transmission is disabled by default so you cannot accidentally desync your key fob; find saved captures under `/ext/apps_data/proto_pirate/saved`.

## Pack notes

Keyfob analysis toolkit that can decode and decrypt keys (no emulation).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/RocketGod-git/ProtoPirate)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate)
- [← All Pack Apps](/apps/pack/)
