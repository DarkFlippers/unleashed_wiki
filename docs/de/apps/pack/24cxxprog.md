---
title: "24Cxx Programmer"
description: "EEPROM-24Cxx-Programmierer über I2C mit Optionen zum Lesen, Schreiben, Löschen sowie Dumpen und Wiederherstellen."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

EEPROM-24Cxx-Programmierer über I2C mit Optionen zum Lesen, Schreiben, Löschen sowie Dumpen und Wiederherstellen.

![24Cxx Programmer-Screenshot auf dem Flipper Zero](/pack/screens/24cxxprog.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Autor** | @Dr.Mosfet |
| **Version** | `2.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/24cxxprog) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen 24Cxx-I2C-EEPROM-Chip mit Flipper `C0` (`SCL`), `C1` (`SDA`), `3.3V` und `GND`.
- Öffne `Apps → GPIO → Programmers → 24Cxx Programmer`, um zu lesen (scrollbarer Hex-Viewer), gezielt Adressen zu beschreiben oder byte-, seitenweise oder komplett zu löschen.
- Erstelle oder restauriere `.bin`- und `.rom`-Backups in `/ext/24cxxprog` mit Live-Fortschrittsanzeige.
- Konfiguriere I2C-Adresse (`0x50`–`0x57`), automatische/manuelle Speichergröße (`1KB`–`64KB`+) und Seitengröße (`8`–`256` Bytes); Einstellungen bleiben über Neustarts hinweg erhalten.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/kamylwnb/24cxxprog)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/24cxxprog)
- [← Alle Pack-Apps](/de/apps/pack/)
