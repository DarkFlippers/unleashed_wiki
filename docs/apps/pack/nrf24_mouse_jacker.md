---
title: "[NRF24] Mouse Jacker"
description: "App works with NRF24 Sniffer app to perform mousejack attacks."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

App works with NRF24 Sniffer app to perform mousejack attacks.

![[NRF24] Mouse Jacker screenshot on Flipper Zero](/pack/screens/nrf24_mouse_jacker.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Author** | @mothball187 & @xMasterX |
| **Version** | `1.2` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an NRF24 module over SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) plus `B2` (pin 6) and power.
- Capture target addresses first with `[NRF24] Sniffer` into `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Open `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, pick a target address, and select a `.txt` payload from `/ext/badusb`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← All Pack Apps](/apps/pack/)
