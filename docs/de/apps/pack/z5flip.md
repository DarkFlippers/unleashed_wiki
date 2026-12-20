---
title: "Z5Flip"
description: "Z5Flip: Schlüsseldatenbank-Editor für IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: Schlüsseldatenbank-Editor für IronLogic Z-5R.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Autor** | Tobirg |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/z5flip) |

## Verwendung

- Verbinde ein IronLogic-Z-5R-I2C-EEPROM (24C64/24C32) mit Flipper `C0` (Pin 16, SCL) und `C1` (Pin 15, SDA).
- Öffne `Apps → GPIO → Programmers → Z5Flip`, um Schlüsseldatenbank-Einträge zu lesen, zu bearbeiten, zu markieren, zu löschen und zu schreiben.
- Importiere/exportiere BaseZ5R-`.bin`-Dateien in `/ext/apps_data/z5flip` oder exportiere Schlüssel als `.ibtn` (`/ext/ibutton`) und `.rfid` (`/ext/lfrfid`).

## Pack-Hinweise

Liest, bearbeitet und schreibt Schlüsseldatenbanken von IronLogic-Z-5R-Zutrittscontrollern direkt über I2C-EEPROM (24C64/24C32), inklusive BaseZ5R-`.bin`-Import/Export und `.ibtn`/`.rfid`-Schlüsselexport.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/Tobirg/z5flip)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/z5flip)
- [← Alle Pack-Apps](/de/apps/pack/)
