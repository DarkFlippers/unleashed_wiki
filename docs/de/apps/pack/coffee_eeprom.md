---
title: "Coffee EEPROM"
description: "Liest und bearbeitet EEPROM-Speicherchips kompatibler Espresso- und Kaffeemaschinen über GPIO."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Liest und bearbeitet EEPROM-Speicherchips kompatibler Espresso- und Kaffeemaschinen über GPIO.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autor** | wh00hw |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde den EEPROM-Chip der Kaffeemaschine mit den I2C-Pins des Flippers (`C0` SCL / `C1` SDA).
- Öffne `Apps → GPIO → Programmers → Coffee EEPROM`, um den Chipinhalt auszulesen, zu bearbeiten und zurückzuschreiben.
- EEPROM-`.bin`-Dumps werden in `/ext/apps_data/coffee_eeprom/Dump` gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Alle Pack-Apps](/de/apps/pack/)
