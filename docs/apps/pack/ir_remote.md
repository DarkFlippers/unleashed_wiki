---
title: "IR Remote"
description: "Bind any IR remote button to each button on flipper d-pad, provides another way to use flipper as IR remote."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Bind any IR remote button to each button on flipper d-pad, provides another way to use flipper as IR remote.

![IR Remote screenshot on Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/ir_remote.fap` |
| **Author** | @Hong5489 & @friebel & @d4ve10 |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Place `.txt` mappings in `/ext/infrared/remote` (or `/ext/ir_remote`): `REMOTE: /ext/infrared/<file>.ir` with short (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) and hold (`UPHOLD`..`OKHOLD`) signal names.
- Add `REPEATSIGNAL: false` to disable repeating on hold, separate up to 11 remotes in one file with blank lines, and optionally select internal or external IR (`5V` pin 1 supported).
- Open `Apps → Infrared → IR Remote`, pick a `.txt` config, press/hold buttons to transmit, and hold `Back` to exit.

## Pack notes

improvements by friebel - Hold Option, RAW support by d4ve10.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Hong5489/ir_remote)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← All Pack Apps](/apps/pack/)
