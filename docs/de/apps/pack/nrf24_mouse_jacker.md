---
title: "[NRF24] Mouse Jacker"
description: "Arbeitet mit der NRF24-Sniffer-App zusammen, um Mousejack-Angriffe durchzuführen."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Arbeitet mit der NRF24-Sniffer-App zusammen, um Mousejack-Angriffe durchzuführen.

![[NRF24] Mouse Jacker-Screenshot auf dem Flipper Zero](/pack/screens/nrf24_mouse_jacker.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `NRF24` |
| **SD-Pfad** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Autor** | @mothball187 & @xMasterX |
| **Version** | `1.2` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein NRF24-Modul über SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) sowie `B2` (Pin 6) und Stromversorgung.
- Erfasse zuerst Zieladressen mit `[NRF24] Sniffer` in `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Öffne `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, wähle eine Zieladresse und starte ein `.txt`-Payload aus `/ext/badusb`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← Alle Pack-Apps](/de/apps/pack/)
