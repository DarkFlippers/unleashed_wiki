---
title: "NRF24 Batch"
description: "Führt nRF24L01+-Scan-, Sniffing- und Injektionsbefehle im Stapelbetrieb aus Skripten auf der SD-Karte aus."
pack: extra
category: "GPIO"
appid: "nrf24_batch"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch"]
---
# NRF24 Batch

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_batch.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Führt nRF24L01+-Scan-, Sniffing- und Injektionsbefehle im Stapelbetrieb aus Skripten auf der SD-Karte aus.

![NRF24 Batch-Screenshot auf dem Flipper Zero](/pack/screens/nrf24_batch.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24_batch.fap` |
| **Autor** | bolknote |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hangman) |

## Verwendung

- Verbinde ein nRF24L01+-Modul mit Flipper-SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (Pin 6) und bei Bedarf 5V (Pin 1).
- Lege `.txt`-Batch-Befehlsskripte in `/ext/nrf24batch` ab.
- Öffne `Apps → GPIO → NRF24 → NRF24 Batch` und wähle ein Skript, um automatisierte Scan-, Sniff- oder Injection-Schritte auszuführen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hangman)
- [← Alle Pack-Apps](/de/apps/pack/)
