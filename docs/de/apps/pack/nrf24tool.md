---
title: "NRF24 Tool"
description: "Hilfsprogramm für den nRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Hilfsprogramm für den nRF24L01.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Autor** | S. Terrier |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein nRF24L01+-Modul mit Flipper-SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) und `B2` (Pin 6).
- Öffne `Apps → GPIO → NRF24 → NRF24 Tool` und wähle `Reception`, `Emission`, `Sniffer` oder `Bad Mouse`.
- Adresslisten, Einstellungen und RX/TX-Logs liegen in `/ext/apps_data/nrf24tool/`; `Bad Mouse` nutzt `.txt`-Skripte und `.kl`-Layouts aus `/ext/badusb`.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/OuinOuin74/nrf24tool)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Alle Pack-Apps](/de/apps/pack/)
