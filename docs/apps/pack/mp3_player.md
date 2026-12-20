---
title: "MP3 Player"
description: "Play any MP3 through the internal speaker, a MAX98357A I2S amplifier, or a filtered PAM8403."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Media / Players</span>
</div>

Play any MP3 through the internal speaker, a MAX98357A I2S amplifier, or a filtered PAM8403.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Media |
| **Subfolder** | `Players` |
| **SD path** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Author** | Coolshrimp |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/mp3_player) |

## How to use

- Copy MP3 files into `/ext/music` on the SD card, then open `Apps → Media → Players → MP3 Player`.
- Play tracks via the internal speaker, a MAX98357A I2S amp, or a filtered PAM8403.
- Wire external audio hardware to GPIO `A4`/`A6`/`A7`/`B3` and 5V (`pin 1`); settings save in `/ext/apps_data/mp3_player`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/mp3_player)
- [← All Pack Apps](/apps/pack/)
