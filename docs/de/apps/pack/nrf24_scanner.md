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

![NRF24 Scanner-Screenshot auf dem Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Autor** | vad7 |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein nRF24L01+-Modul mit Flipper-GPIO: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ unverbunden lassen; bei Instabilität 3,3–10-µF-Kondensator zwischen VCC/GND setzen).
- Öffne `Apps → GPIO → NRF24 → NRF24 Scanner`; die App startet im `sniff`-Modus und sucht nach gültigen Enhanced-ShockBurst- oder Rohpaketen (max. 23-Byte-RAW-Payload).
- Navigiere Menüs mit `Up`/`Down`, passe Einstellungen (1/2-Byte-CRC, ESB, Mindest-Payload) oder Listenansicht mit `Left`/`Right` an, wähle den Modus mit kurzem `OK` und sekundäre Aktionen mit langem `OK`.
- Erkannte Adressen und Logs werden als `.txt`-Dateien in `/ext/nrf24scan` gespeichert und können erneut gesendet werden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/vad7/nrf24scan)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Alle Pack-Apps](/de/apps/pack/)
