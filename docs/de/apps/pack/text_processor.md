---
title: "Text processor"
description: "Dateien bis zu 2 GB direkt auf dem Flipper Zero als UTF-8-Text (Lateinisch und Kyrillisch) oder HEX erstellen, ansehen und bearbeiten – mit integrierter Bildschirmtastatur."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge / Editors</span>
</div>

Dateien bis zu 2 GB direkt auf dem Flipper Zero als UTF-8-Text (Lateinisch und Kyrillisch) oder HEX erstellen, ansehen und bearbeiten – mit integrierter Bildschirmtastatur.

![Text processor-Screenshot auf dem Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Werkzeuge |
| **Unterordner** | `Editors` |
| **SD-Pfad** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Autor** | @Fortunate |
| **Version** | `2.5` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Editors → Text processor`: Auf dem Startbildschirm öffnet `Left` die Hilfe, `OK` die Dateiliste und `Right` eine neue Datei (der zuletzt genutzte Ordner wird zwischen Starts gemerkt).
- Neue Datei: Ordner wählen (`Up`/`Down` auswählen, `Right` öffnen, `Left` eine Ebene hoch), `OK` drücken, Namen eingeben (`.txt` steht bereits hinter dem Cursor; mit `DEL` ändern) und auf der Bildschirmtastatur `OK` drücken.
- Ansicht & Bearbeiten: `Up`/`Down` zeilenweise, `Left`/`Right` seitenweise (gedrückt halten beschleunigt), `OK` wechselt in Bearbeiten/Tippen, `Back` geht zurück, langes `OK` wechselt zwischen Text und HEX, langes `Back` beendet mit Speicherabfrage.
- Eingabe: kurzes `OK` für Klein-, langes `OK` für Großbuchstaben; `DEL` löscht nach dem Cursor (halten löscht davor); die Taste oben rechts wechselt `ABC` (Englisch), `123` (Ziffern/Symbole) und `АБВ` (Russisch). Im HEX-Modus ändert `Up`/`Down` die Ziffer, `Left`/`Right` wählt sie und `++` am Dateiende hängt ein Byte an.
- Grenzen: liest Dateien bis `2 GB` in Blöcken; bis zu `8 KB` neuer Text zwischen Speicherungen; Kyrillisch funktioniert im UTF-8-Inhalt (nicht in neuen Dateinamen); Größenänderungen erfordern freien SD-Speicher mindestens in Dateigröße.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← Alle Pack-Apps](/de/apps/pack/)
