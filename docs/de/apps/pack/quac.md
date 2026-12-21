---
title: "Quac!"
description: "Universal-Fernbedienung für Schnellaktionen: Organisiere und starte Sub-GHz-, Infrarot-, NFC-, RFID- und Playlist-Aktionen aus einem Menü."
pack: base
category: "Tools"
appid: "quac"
lastUpdated: false
original: ["https://github.com/rdefeo/quac", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac"]
---
# Quac!

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/quac.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

Universal-Fernbedienung für Schnellaktionen: Organisiere und starte Sub-GHz-, Infrarot-, NFC-, RFID- und Playlist-Aktionen aus einem Menü.

![Quac!-Screenshot auf dem Flipper Zero](/pack/screens/quac.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/quac.fap` |
| **Autor** | Roberto De Feo |
| **Version** | `0.10.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/quac) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/rdefeo/quac" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Zeichne Signale zuerst in den nativen Flipper-Apps auf und öffne dann `Apps → Tools → Quac!`, um `.sub`-, `.ir`-, `.nfc`-, `.rfid`-, `.ibtn`-, `.picopass`- und Playlist-Dateien aus einem Menü zu starten.
- Drücke `OK`, um einen Ordner zu öffnen oder ein Signal zu senden (blaue LED blinkt beim Senden), `Up`/`Down` zum Navigieren und `Back` für eine Ebene höher.
- Halte `Right` auf einem Eintrag gedrückt für `* IMPORT ALL *`, `Import Here`, `Import Link Here`, `Create Group`, `Rename` oder `Delete`.
- Standard-Emulationsdauern (`RFID` 2,5 s; `NFC`/`iButton`/`Picopass` 1 s) und Layoutoptionen lassen sich unter `Settings` anpassen; Rolling-Code-`.sub`-Dateien sichern den Zählerstand nach dem Senden automatisch neu.

## Pack-Hinweise

Diverse Korrekturen von @WillyJL, Korrekturen für „Last SubGHz“ und Link-Dateien von @xMasterX sowie erste Sub-GHz-Fixes von Dmitry.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/rdefeo/quac)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/quac)
- [← Alle Pack-Apps](/de/apps/pack/)
