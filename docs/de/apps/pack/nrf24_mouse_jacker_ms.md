---
title: "Mouse Jacker MS"
description: "Mouse-Jacker-MS-Anwendung für den Flipper Zero (GPIO)."
pack: extra
category: "GPIO"
appid: "nrf24_mouse_jacker_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms"]
---
# Mouse Jacker MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Mouse-Jacker-MS-Anwendung für den Flipper Zero (GPIO).

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker_ms.fap` |
| **Autor** | bolknote |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hangman) |

## Verwendung

- Verbinde ein nRF24L01+-Modul mit Flipper-SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) und `B2` (Pin 6).
- Lege `.txt`-Skripte oder Zieldateien in `/ext/mousejacker` ab (oder Sniff-Logs in `/ext/apps_data/nrf24_sniffer_ms`).
- Öffne `Apps → GPIO → NRF24 → Mouse Jacker MS`, um ein Ziel auszuwählen und Payloads auszuführen.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hangman)
- [← Alle Pack-Apps](/de/apps/pack/)
