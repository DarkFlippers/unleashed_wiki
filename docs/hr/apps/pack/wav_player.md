---
title: "WAV Player"
description: "Audio reproduktor za WAV datoteke; preporučuje se pretvorba u neoznačeni 8-bitni PCM stereo, ali može raditi i s drugim formatima."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Mediji / Players</span>
</div>

Audio reproduktor za WAV datoteke; preporučuje se pretvorba u neoznačeni 8-bitni PCM stereo, ali može raditi i s drugim formatima.

![Snimka zaslona aplikacije WAV Player na Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Mediji |
| **Podmapa** | `Players` |
| **Putanja na SD kartici** | `/ext/apps/Media/Players/wav_player.fap` |
| **Autor** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Verzija** | `1.4` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/wav_player) |

## Kako koristiti

- Spremite 8-bitne ili 16-bitne mono/stereo `.wav` datoteke u `/ext/wav_player` na svojoj microSD kartici.
- Otvorite `Apps → Media → Players → WAV Player` i odaberite `.wav` datoteku za reprodukciju putem ugrađenog zvučnika.
- Po želji preuzmite vanjski audio izlaz izravno s GPIO pina `A6` (pin 3).

## Napomene paketa

Ispravio i poboljšao LTVA1 -> Također šalje zvuk na pin `PA6` `3(A6)`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Flipper Lab katalog](https://lab.flipper.net/apps/wav_player)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
