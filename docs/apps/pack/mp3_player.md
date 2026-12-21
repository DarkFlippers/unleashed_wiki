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

![MP3 Player screenshot on Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Media |
| **Subfolder** | `Players` |
| **SD path** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Author** | Coolshrimp |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/mp3_player) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Place MP3 files in `/ext/music` (or select another directory via the built-in folder picker) and open `Apps → Media → Players → MP3 Player`.
- Choose one output at a time (`Internal`, `MAX98357A`, or `PAM8403`) with volume, repeat, and pinout reference in-app; settings save in `/ext/apps_data/mp3_player`.
- Wire external hardware to GPIO `A4`/`A6`/`A7`/`B3` and `5V` (pin 1); `PAM8403` outputs a 500 kHz PDM stream on `pin 3`/`PA6` and requires an external RC low-pass filter.
- Internal piezo speaker playback is very quiet and low-fidelity due to hardware limits; an external `MAX98357A` I2S amp is recommended for loud, clear audio.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/mp3_player)
- [← All Pack Apps](/apps/pack/)
