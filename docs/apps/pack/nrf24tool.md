---
title: "NRF24 Tool"
description: "Utility app for NRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Utility app for NRF24L01.

![NRF24 Tool screenshot on Flipper Zero](/pack/screens/nrf24tool.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Author** | S. Terrier |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/OuinOuin74/nrf24tool" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an nRF24L01+ module to Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) and `B2` (pin 6), then open `Apps → GPIO → NRF24 → NRF24 Tool`.
- Use `Emission` (TX) to send custom packets in hex, ASCII, or batch from a text file with logging, and `Reception` (RX) to capture packets (`OK` toggles hex/ASCII display).
- Use `Sniffer` to passively detect and save Unifying receiver addresses, then run `Bad Mouse` to inject keyboard scripts.
- Address lists, settings, and RX/TX logs save in `/ext/apps_data/nrf24tool/`; `Bad Mouse` uses `.txt` scripts and `.kl` layouts from `/ext/badusb`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/OuinOuin74/nrf24tool)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← All Pack Apps](/apps/pack/)
