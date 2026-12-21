---
title: "Spectrum Analyzer"
description: "Displays a spectrogram chart to visually represent RF signals around you."
pack: base
category: "Sub-GHz"
appid: "spectrum_analyzer"
lastUpdated: false
original: ["https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer"]
---
# Spectrum Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spectrum_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Displays a spectrogram chart to visually represent RF signals around you.

![Spectrum Analyzer screenshot on Flipper Zero](/pack/screens/spectrum_analyzer.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Analyzers` |
| **SD path** | `/ext/apps/Sub-GHz/Analyzers/spectrum_analyzer.fap` |
| **Author** | @xMasterX & @theY4Kman & @ALEEF02 & @LittleHelper00 (original by @jolcese) |
| **Version** | `1.6` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/spectrum_analyzer) |

## How to use

- Open `Apps → Sub-GHz → Analyzers → Spectrum Analyzer` to plot live Sub-GHz signal amplitude across frequency.
- Use `Left`/`Right` to change bands, `Up`/`Down` to zoom, `OK` to adjust span width, and long-press `OK` to toggle `DEFAULT`/`NARROW` (58 kHz) mode.
- Read brief bursts from the persistent `Last:` peak label; your view settings save automatically on exit.

## Pack notes

Ultra Narrow mode & scan channels non-consecutively + Many improvements by @ALEEF02 & @LittleHelper00.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/spectrum_analyzer)
- [← All Pack Apps](/apps/pack/)
