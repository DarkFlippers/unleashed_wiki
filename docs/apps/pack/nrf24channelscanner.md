---
title: "Channel Scanner"
description: "Scans 2.4Ghz frequency for usage data."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Scans 2.4Ghz frequency for usage data.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Author** | htotoo |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/nrf24channelscanner) |

## How to use

- Connect an nRF24L01+ module to Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6), and 5V (pin 1) if required.
- Open `Apps → GPIO → NRF24 → Channel Scanner` to view live 2.4 GHz channel occupancy across the spectrum.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/htotoo/NRF24ChannelScanner)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/nrf24channelscanner)
- [← All Pack Apps](/apps/pack/)
