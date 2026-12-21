---
title: "ProtoView"
description: "Digital signal detection, visualization, editing and reply tool."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Digital signal detection, visualization, editing and reply tool.

![ProtoView screenshot on Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Analyzers` |
| **SD path** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Author** | @antirez & (fixes by @xMasterX) |
| **Version** | `1.3` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/protoview) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Analyzers → ProtoView` to capture and visualize raw Sub-GHz pulse trains.
- Press `Left` and `Right` to cycle between waveform views, frequency/modulation settings, protocol decoders, and editing/replay screens; press `Back` to return to the longest coherent signal.
- Built-in decoders identify TPMS sensors (Renault, Toyota, Schrader, Citroen, Ford), Microchip HCS200/300/301 KeeLoq, Oregon thermometer v2, and PT2262/SC5262 remotes.
- Decoded signals can be resampled into clean theoretical pulse widths and retransmitted.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/antirez/protoview)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/protoview)
- [← All Pack Apps](/apps/pack/)
