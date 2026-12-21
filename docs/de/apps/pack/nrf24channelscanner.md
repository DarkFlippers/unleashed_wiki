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

![Channel Scanner-Screenshot auf dem Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Autor** | htotoo |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/nrf24channelscanner) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein nRF24L01+-Modul: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ frei lassen; bei Instabilität 3,3–10-µF-Kondensator zwischen VCC/GND setzen).
- Öffne `Apps → GPIO → NRF24 → Channel Scanner`, drücke kurz `OK` für Start/Stopp eines Durchlaufs oder lang `OK` für einen Endlos-Scan bis zum Stoppen.
- Prüfe im gestoppten Zustand Kanalfrequenzen mit `Left`/`Right` (kurz 1 Schritt, lang 10 Schritte) und ändere mit `Up`/`Down` die Verweilzeit pro Kanal (empfohlen `150 us`).
- Halte `Back` gedrückt zum Beenden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/htotoo/NRF24ChannelScanner)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Alle Pack-Apps](/de/apps/pack/)
