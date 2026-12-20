---
title: "UHF Expansion"
description: "UHF-RFID-Inventarleser über GPIO-UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

UHF-RFID-Inventarleser über GPIO-UART.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `UHF` |
| **SD-Pfad** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Autor** | MTools Tec |
| **Version** | `1.9` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/uhf_expansion) |

## Verwendung

- Verbinde ein MTools-UHF-Erweiterungsboard mit Flipper-UART (`TX` 13 / `RX` 14) sowie den Steuerpins `A7` (Pin 2) und `C0` (Pin 16).
- Öffne `Apps → GPIO → UHF → UHF Expansion` für Inventur-Scans, EPC-Filter, Lesen/Schreiben von Tag-Speicher und Regions-Presets (FCC, ETSI, CHN, benutzerdefiniert).
- Gespeicherte Tag-Bibliotheken liegen unter `/ext/apps_data/uhf_expansion/`.

## Pack-Hinweise

UHF-RFID-Inventarisierung, Tag-Speicher lesen/schreiben, EPC-Filterung, Regions-/Frequenzvoreinstellungen (FCC, ETSI, CHN, benutzerdefiniert) und Bibliothek gespeicherter Tags für das MTools-UHF-Erweiterungsboard.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/mtoolstec/fz-uhf-expansion)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/uhf_expansion)
- [← Alle Pack-Apps](/de/apps/pack/)
