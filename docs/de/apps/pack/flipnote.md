---
title: "FlipNote"
description: "Ein vollwertiger Texteditor für den Flipper Zero. Dateien direkt auf dem Gerät öffnen, bearbeiten und speichern."
pack: base
category: "Tools"
appid: "flipnote"
lastUpdated: false
original: ["https://github.com/morty517/flipnote", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote"]
---
# FlipNote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipnote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge / Editors</span>
</div>

Ein vollwertiger Texteditor für den Flipper Zero. Dateien direkt auf dem Gerät öffnen, bearbeiten und speichern.

![FlipNote-Screenshot auf dem Flipper Zero](/pack/screens/flipnote.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Werkzeuge |
| **Unterordner** | `Editors` |
| **SD-Pfad** | `/ext/apps/Tools/Editors/flipnote.fap` |
| **Autor** | morty517 |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipnote) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/morty517/flipnote" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Editors → FlipNote`; streamt große SD-Karten-Dateien über einen ca. 80-zeiligen virtuellen Puffer mit umschaltbaren Zeilennummern und 8 Zoomstufen (`0.25×`–`2.00×`).
- Editor: `Up`/`Down` wechselt Zeilen, `Left`/`Right` scrollt horizontal, kurzes `OK` fügt eine Leerzeile ein, langes `OK` bearbeitet (`: " / \ | ? *`-Symbole), kurzes `Back` öffnet das Menü, langes `Back` beendet.
- Menü: `Left`/`Right` wechselt die Tabs `F` (File), `E` (Edit) und `V` (View), `Up`/`Down` wählt aus, `OK` führt aus und `Back` schließt.
- Nutze `Save As` mit vollem Pfad (z. B. `/ext/notes/todo.txt`) oder Dateinamen sowie `E` für `Find` (`Up`/`Down` springt zwischen Treffern, `Back` beendet), `Find+Replace`, `Copy Line`, `Paste Line`, `Delete row` und `Goto Row`.

## Pack-Hinweise

+ eigene Tastatur mit zusätzlichen Sonderzeichen hinzugefügt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/morty517/flipnote)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipnote)
- [← Alle Pack-Apps](/de/apps/pack/)
