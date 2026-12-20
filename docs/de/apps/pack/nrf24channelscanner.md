---
title: "Channel Scanner"
description: "Scannt das 2,4-GHz-Band zur Auswertung der Kanalbelegung."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Scannt das 2,4-GHz-Band zur Auswertung der Kanalbelegung.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Autor** | htotoo |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/nrf24channelscanner) |

## Verwendung

- Verbinde ein nRF24L01+-Modul mit Flipper-SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (Pin 6) und bei Bedarf 5V (Pin 1).
- Öffne `Apps → GPIO → NRF24 → Channel Scanner`, um die aktuelle 2,4-GHz-Kanalbelegung im Spektrum anzuzeigen.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/htotoo/NRF24ChannelScanner)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Alle Pack-Apps](/de/apps/pack/)
