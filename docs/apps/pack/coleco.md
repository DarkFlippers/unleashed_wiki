---
title: "RC2014 ColecoVision"
description: "Interface with an RC2014 ColecoVision retro computer setup through the Flipper Zero GPIO header."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Interface with an RC2014 ColecoVision retro computer setup through the Flipper Zero GPIO header.

![RC2014 ColecoVision screenshot on Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/coleco.fap` |
| **Author** | ezod |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Requires an RC2014 equipped with a `TMS9918A` Video Card, `SN76489` Sound Card, a ColecoVision controller-port RC2014 module (8 data lines + mode select), and a Flipper GPIO multiplexing board.
- Connect the GPIO multiplexing interface to the Flipper Zero GPIO header (uses configurable GPIO pins and `5V` on pin 1); stock pageable ROM modules must be modified for ColecoVision port addresses.
- Open `Apps → GPIO → RC2014 ColecoVision` to use the Flipper Zero as a ColecoVision game controller for the RC2014.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← All Pack Apps](/apps/pack/)
