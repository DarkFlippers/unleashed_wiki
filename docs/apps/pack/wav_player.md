---
title: "WAV Player"
description: "Audio player for WAV files, recommended to convert files to unsigned 8-bit PCM stereo, but it may work with others too."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Media / Players</span>
</div>

Audio player for WAV files, recommended to convert files to unsigned 8-bit PCM stereo, but it may work with others too.

![WAV Player screenshot on Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Media |
| **Subfolder** | `Players` |
| **SD path** | `/ext/apps/Media/Players/wav_player.fap` |
| **Author** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Version** | `1.4` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/wav_player) |

## How to use

- Place 8-bit or 16-bit mono/stereo `.wav` files into `/ext/wav_player` on your microSD card.
- Open `Apps → Media → Players → WAV Player` and pick a `.wav` file to play through the internal speaker.
- Optionally tap external audio output directly from GPIO pin `A6` (pin 3).

## Pack notes

Fixed and improved by LTVA1 -> Also outputs audio on `PA6` `3(A6)` pin.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/wav_player)
- [← All Pack Apps](/apps/pack/)
