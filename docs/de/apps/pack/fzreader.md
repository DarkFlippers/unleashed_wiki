---
title: "FZReader"
description: "E-Book-Reader für EPUB-Dateien."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

E-Book-Reader für EPUB-Dateien.

![FZReader-Screenshot auf dem Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/fzreader.fap` |
| **Autor** | @leptopt1los |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/fzreader) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Lege unverschlüsselte `.epub`-Bücher auf der SD-Karte ab, öffne `Apps → Tools → FZReader` und wähle ein Buch (unterstützt lateinische und kyrillische Schrift; kein ZIP64, keine Bilder oder Tabellenlayouts).
- Lesesteuerung: `Left`/`Right` blättert, `Up`/`Down` halten ändert die Schriftgröße, `OK` öffnet Buchinfo & Seitensprung, `Back` wählt ein anderes Buch und `Back` halten speichert Position und beendet.
- Auf dem Info-/Sprungbildschirm: `Left`/`Right` tippen springt 1 Seite oder halten beschleunigt (`1`→`2`→`4`→...→`64` Seiten), `OK` springt, `Back` bricht ab und `Back` halten speichert und beendet.
- Leseposition und Schriftgröße werden in `/ext/apps_data/fzreader/state.txt` gespeichert und öffnen das letzte Buch automatisch wieder, solange Pfad und Dateigröße übereinstimmen.

## Pack-Hinweise

EPUB-E-Book-Reader – Kyrillisch und Lateinisch, einstellbare Schriftgröße, Kapitel-/Seitensprung sowie Speichern und Wiederherstellen der Leseposition.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Leptopt1los/fzreader)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fzreader)
- [← Alle Pack-Apps](/de/apps/pack/)
