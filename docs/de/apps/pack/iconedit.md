---
title: "IconEdit"
description: "Zeichne und bearbeite 1-Bit-Pixel-Art-Symbole direkt auf dem Flipper Zero und speichere sie auf der SD-Karte."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge / Editors</span>
</div>

Zeichne und bearbeite 1-Bit-Pixel-Art-Symbole direkt auf dem Flipper Zero und speichere sie auf der SD-Karte.

![IconEdit-Screenshot auf dem Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **Unterordner** | `Editors` |
| **SD-Pfad** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Autor** | Roberto De Feo |
| **Version** | `0.7.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/iconedit) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Editors → IconEdit`, um statische und animierte 1-Bit-Icons bis `128×64` (scrollbare Zeichenfläche bei >32 px) mit Pixeln, Linien, Kreisen und Rechtecken zu erstellen oder zu bearbeiten.
- Verwalte Animationsframes (Einfügen, Duplizieren, Löschen, Bildrate) und prüfe die Wiedergabe mit Play/Pause, Zoom und Einzelbild-Vorschub.
- Öffne `.png`- oder `.bmx`-Dateien und speichere als `.png`, mehrframefähiges `.c`, `.bmx` oder `.xbm` unter `/ext/apps_data/iconedit/` (Animationen exportieren nummerierte `.png`/`.xbm`-Dateien in einem Unterordner).
- Sende `.c`-Icon-Ausgaben direkt per USB an den PC (oder empfange binäre `.png`/`.bmx` über den Python-Helfer des Repos), ohne die SD-Karte zu entnehmen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/rdefeo/iconedit)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/iconedit)
- [← Alle Pack-Apps](/de/apps/pack/)
