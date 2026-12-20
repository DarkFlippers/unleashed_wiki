---
title: "Telink SWS"
description: "Telink-SWire-(SWS)-Master: erkennen, RAM/Register auslesen, SPI-Flash dumpen."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Telink-SWire-(SWS)-Master: erkennen, RAM/Register auslesen, SPI-Flash dumpen.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Autor** | ngxson |
| **Version** | `0.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/telink_sws) |

## Verwendung

- Verbinde die Telink-TLSR-SWS-Leitungen mit Flipper-GPIO `C0` (Pin 16), `C1` (Pin 15) und `C3` (Pin 7) sowie GND.
- Öffne `Apps → GPIO → Programmers → Telink SWS` und nutze den CLI-Befehl `sws`, um Chips zu prüfen, RAM/Register auszulesen und SPI-Flash zu dumpen.

## Pack-Hinweise

SWire-(SWS)-Master für Telink-TLSR-Chips – erkennen, RAM/Register lesen und SPI-Flash per Bitbang dumpen, gesteuert über den `sws`-CLI-Befehl.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/ngxson/flipper-telink)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/telink_sws)
- [← Alle Pack-Apps](/de/apps/pack/)
