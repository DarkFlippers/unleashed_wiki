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

![UHF Expansion-Screenshot auf dem Flipper Zero](/pack/screens/uhf_expansion.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde die MTools-UHF-Erweiterung über USART (115200 Baud): `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→Active-Low `RST`, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Öffne `Apps → GPIO → UHF → UHF Expansion` für `Inventory Scan` (inkl. Tags ohne EPC per TID), `TID Decoder`, `EPC Fuzzing` und `EPC ASCII` (12-Zeichen-96-Bit-EPC-Editor).
- Nutze `EPC Filter`, um groß-/kleinschreibungsunabhängige ASCII-Treffer per Piepton/Anzeige zu melden (`Back` bearbeitet den Filter, `Right` schaltet Nur-Liste um) und lies/schreibe gezielt EPC-, TID- oder User-Bänke.
- Konfiguriere Regionspresets (`FCC`, `ETSI`, `CHN`, benutzerdefiniert) und `0`–`20 dBm` Sendeleistung; gespeicherte Tag-Bibliotheken liegen in `/ext/apps_data/uhf_expansion/`.

## Pack-Hinweise

UHF-RFID-Inventarisierung, Tag-Speicher lesen/schreiben, EPC-Filterung, Regions-/Frequenzvoreinstellungen (FCC, ETSI, CHN, benutzerdefiniert) und Bibliothek gespeicherter Tags für das MTools-UHF-Erweiterungsboard.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/mtoolstec/fz-uhf-expansion)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/uhf_expansion)
- [← Alle Pack-Apps](/de/apps/pack/)
