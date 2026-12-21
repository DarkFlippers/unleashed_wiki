---
title: "Flipper Share IR"
description: "Direct file transfer between flippers via IR."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Direct file transfer between flippers via IR.

![Flipper Share IR screenshot on Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Author** | @lomalkin |
| **Version** | `1.5` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipper_share_ir) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">upstream documentation</a>.</p>

- On the receiving Flipper, open `Apps → Infrared → Flipper Share IR` and pick `Receive via IR`; on the sender, pick `Send via IR`, choose a file, and press `OK`.
- Keep both top-edge IR windows aimed at each other; transfers run half-duplex at ~130 B/s up to ~30 m line-of-sight without ambient IR interference.
- Uses a resumable protocol with timings chosen to avoid triggering TVs or ACs; MD5-verified files save to `/ext/inbox/`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipper_share_ir)
- [← All Pack Apps](/apps/pack/)
