---
title: "[NRF24] Sniffer"
description: "App captures addresses to use with NRF24 Mouse Jacker app to perform mousejack attacks."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

App captures addresses to use with NRF24 Mouse Jacker app to perform mousejack attacks.

![[NRF24] Sniffer screenshot on Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Author** | @mothball187 & @xMasterX |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an NRF24 module via SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) plus `B2` (pin 6) and power.
- Open `Apps → GPIO → NRF24 → [NRF24] Sniffer` to capture nearby wireless peripheral addresses for `[NRF24] Mouse Jacker`.
- Check `/ext/nrfsniff` for app capture data on the SD card.

## Detailed guide

- [Read the full wiki guide for this app](/gpio/nrf24)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← All Pack Apps](/apps/pack/)
