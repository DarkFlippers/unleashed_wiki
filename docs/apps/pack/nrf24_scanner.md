---
title: "NRF24 Scanner"
description: "Scan 2.4 GHz nRF24L01+ channels to discover active wireless devices and log their addresses."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Scan 2.4 GHz nRF24L01+ channels to discover active wireless devices and log their addresses.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Author** | vad7 |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an nRF24L01+ radio module to Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6), and 5V (pin 1) if needed.
- Open `Apps → GPIO → NRF24 → NRF24 Scanner` to sweep 2.4 GHz channels for active nRF24 transmitters.
- Detected addresses are saved as `.txt` files in `/ext/nrf24scan`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/vad7/nrf24scan)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← All Pack Apps](/apps/pack/)
