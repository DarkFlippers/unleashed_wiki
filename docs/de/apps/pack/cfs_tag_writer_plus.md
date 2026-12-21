---
title: "CFS Tag Writer+"
description: "Liest, beschreibt und klont NFC-Tags von CFS-Filamentspulen."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Liest, beschreibt und klont NFC-Tags von CFS-Filamentspulen.

![CFS Tag Writer+-Screenshot auf dem Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Autor** | BaniMun |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → CFS Tag Writer+` und halte einen Creality-CFS-Spulen-Tag – oder einen beliebigen beschreibbaren generischen `MIFARE Classic 1K`-Tag – an die Rückseite des Flippers.
- Nutze `Reading tags`, um Marke, Material, Farbe, Gewicht, Länge, Seriennummer, UID und die 48-Byte-ASCII+Hex-Payload unter `Raw / Details` auszulesen.
- Nutze `Writing tags` (`brand → material → color → weight`, mit 240 benannten Farbtönen), `Clone & Edit`, `Dual tag (x2)` (mit Wechselhinweis für beide Spulen-Tags) oder `Erasing`.
- Verwalte gespeicherte Standard-`.nfc`-Tags und Vorlagen unter `Saved Tags` und `Template` in `/ext/apps_data/cfs_tag_writer_plus`.

## Pack-Hinweise

CFS-Filamentspulen-NFC-Tags lesen, schreiben, klonen und löschen – Auswahl für Marke/Material/Farbe/Gewicht, Bibliothek gespeicherter Tags und wiederverwendbare Spulenvorlagen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/BaniMun/cfs-tag-writer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← Alle Pack-Apps](/de/apps/pack/)
