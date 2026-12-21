---
title: "[NRF24] Sniffer"
description: "Erfasst Adressen zur Verwendung mit der NRF24-Mouse-Jacker-App für Mousejack-Angriffe."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Erfasst Adressen zur Verwendung mit der NRF24-Mouse-Jacker-App für Mousejack-Angriffe.

![[NRF24] Sniffer-Screenshot auf dem Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Autor** | @mothball187 & @xMasterX |
| **Version** | `1.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein NRF24-Modul über SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) sowie `B2` (Pin 6) und Stromversorgung.
- Öffne `Apps → GPIO → NRF24 → [NRF24] Sniffer`, um Adressen drahtloser Peripheriegeräte in der Nähe für `[NRF24] Mouse Jacker` zu erfassen.
- Erfasste Daten der App findest du unter `/ext/nrfsniff` auf der SD-Karte.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/gpio/nrf24)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← Alle Pack-Apps](/de/apps/pack/)
