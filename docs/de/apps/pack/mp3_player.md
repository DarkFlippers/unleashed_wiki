---
title: "MP3 Player"
description: "Spielt beliebige MP3-Dateien über den internen Lautsprecher, einen MAX98357A-I2S-Verstärker oder einen gefilterten PAM8403 ab."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Medien / Players</span>
</div>

Spielt beliebige MP3-Dateien über den internen Lautsprecher, einen MAX98357A-I2S-Verstärker oder einen gefilterten PAM8403 ab.

![MP3 Player-Screenshot auf dem Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Medien |
| **Unterordner** | `Players` |
| **SD-Pfad** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Autor** | Coolshrimp |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/mp3_player) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Lege MP3-Dateien in `/ext/music` ab (oder wähle über die integrierte Ordnerauswahl ein anderes Verzeichnis) und öffne `Apps → Media → Players → MP3 Player`.
- Wähle jeweils einen Ausgang (`Internal`, `MAX98357A` oder `PAM8403`) mit Lautstärke, Wiederholung und Pinout-Referenz in der App; Einstellungen speichern in `/ext/apps_data/mp3_player`.
- Verbinde externe Hardware mit GPIO `A4`/`A6`/`A7`/`B3` und `5V` (Pin 1); `PAM8403` gibt einen 500-kHz-PDM-Stream an `pin 3`/`PA6` aus und benötigt einen externen RC-Tiefpassfilter.
- Die Wiedergabe über den internen Piezo-Lautsprecher ist hardwarebedingt sehr leise und dumpf; für lauten, klaren Klang wird ein externer `MAX98357A`-I2S-Verstärker empfohlen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/mp3_player)
- [← Alle Pack-Apps](/de/apps/pack/)
