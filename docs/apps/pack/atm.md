---
title: "ATM player"
description: "ATM music player from Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Media / Players</span>
</div>

ATM music player from Arduventure.

![ATM player screenshot on Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Media |
| **Subfolder** | `Players` |
| **SD path** | `/ext/apps/Media/Players/atm.fap` |
| **Author** | @apfxtech |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Media → Players → ATM player` to play 4-channel ATMsynth chiptune tracks.
- Place `.atm` text DSL track files in `/ext/apps_assets/ATM/`; the player compiles them into ATM bytecode on load.
- Track syntax uses `ATM1`, optional `NAME`, `ENTRY a b c d`, `TRACK ... ENDTRACK`, and `END` (with `#` comments, `NOTE 0..63`, `DELAY`, loops, tempo/volume/vibrato, and `DB` raw bytes).
- Use the D-pad and `OK` to control playback and press `Back` to exit.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/apfxtech/FlipperATM)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← All Pack Apps](/apps/pack/)
