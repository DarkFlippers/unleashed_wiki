---
title: "WAV Player"
description: "Audioplayer für WAV-Dateien; empfohlen wird die Konvertierung in vorzeichenloses 8-Bit-PCM-Stereo, andere Formate funktionieren unter Umständen ebenfalls."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Medien / Players</span>
</div>

Audioplayer für WAV-Dateien; empfohlen wird die Konvertierung in vorzeichenloses 8-Bit-PCM-Stereo, andere Formate funktionieren unter Umständen ebenfalls.

![WAV Player-Screenshot auf dem Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Medien |
| **Unterordner** | `Players` |
| **SD-Pfad** | `/ext/apps/Media/Players/wav_player.fap` |
| **Autor** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/wav_player) |

## Verwendung

- Lege 8-Bit- oder 16-Bit-Mono/Stereo-`.wav`-Dateien in `/ext/wav_player` auf deiner microSD-Karte ab.
- Öffne `Apps → Media → Players → WAV Player` und wähle eine `.wav`-Datei zur Wiedergabe über den internen Lautsprecher.
- Optional kannst du das externe Audiosignal direkt an GPIO-Pin `A6` (Pin 3) abgreifen.

## Pack-Hinweise

Korrigiert und verbessert von LTVA1 -> Gibt Audio außerdem über Pin `PA6` `3(A6)` aus.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/wav_player)
- [← Alle Pack-Apps](/de/apps/pack/)
