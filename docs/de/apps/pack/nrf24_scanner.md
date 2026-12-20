---
title: "NRF24 Scanner"
description: "Scannt 2,4-GHz-Kanäle per nRF24L01+, um aktive Funkgeräte zu finden und deren Adressen zu protokollieren."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Scannt 2,4-GHz-Kanäle per nRF24L01+, um aktive Funkgeräte zu finden und deren Adressen zu protokollieren.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Autor** | vad7 |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein nRF24L01+-Funkmodul mit Flipper-SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (Pin 6) und bei Bedarf 5V (Pin 1).
- Öffne `Apps → GPIO → NRF24 → NRF24 Scanner`, um 2,4-GHz-Kanäle nach aktiven nRF24-Sendern abzusuchen.
- Erkannte Adressen werden als `.txt`-Dateien in `/ext/nrf24scan` gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/vad7/nrf24scan)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Alle Pack-Apps](/de/apps/pack/)
