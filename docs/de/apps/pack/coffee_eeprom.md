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

![Coffee EEPROM-Screenshot auf dem Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autor** | wh00hw |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde das Kaffeemaschinen-EEPROM mit Flipper-GPIO: `SDA` → Pin 15 (`C1`), `SCL` → Pin 16 (`C0`), `VCC` (`3.3V`) → Pin 9, `GND` → Pin 18, mit zwei `4.7kΩ`-Pull-up-Widerständen (`SDA`→`VCC` und `SCL`→`VCC`).
- Öffne `Apps → GPIO → Programmers → Coffee EEPROM`, um beim Laden das aktuelle Guthaben auszulesen.
- Steuerung: `Left` lädt einen `.bin`-Dump vom Speicher, `Right` sichert den EEPROM-`.bin`-Dump nach `/ext/apps_data/coffee_eeprom/Dump` und `OK` gedrückt halten öffnet den Guthaben-Editor.
- Bewege im Guthaben-Editor mit `Left`/`Right` den Zifferncursor und stelle mit `Up`/`Down` den Wert ein (`0.01` bis `655.35`).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Alle Pack-Apps](/de/apps/pack/)
