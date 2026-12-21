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

![NRF24 Tool-Screenshot auf dem Flipper Zero](/pack/screens/nrf24tool.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/OuinOuin74/nrf24tool" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein nRF24L01+-Modul mit Flipper-SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) sowie `B2` (Pin 6) und öffne `Apps → GPIO → NRF24 → NRF24 Tool`.
- Nutze `Emission` (TX), um eigene Pakete in Hex, ASCII oder per Batch aus einer Textdatei mit Logging zu senden, und `Reception` (RX) zum Empfangen (`OK` wechselt Hex/ASCII-Ansicht).
- Nutze `Sniffer`, um Unifying-Empfängeradressen passiv zu erfassen und zu speichern, und starte anschließend `Bad Mouse` zum Injizieren von Tastaturskripten.
- Adresslisten, Einstellungen und RX/TX-Logs werden in `/ext/apps_data/nrf24tool/` gespeichert; `Bad Mouse` nutzt `.txt`-Skripte und `.kl`-Layouts aus `/ext/badusb`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/OuinOuin74/nrf24tool)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Alle Pack-Apps](/de/apps/pack/)
