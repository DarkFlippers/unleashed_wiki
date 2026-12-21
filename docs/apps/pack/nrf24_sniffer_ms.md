---
title: "Sniffer MS"
description: "Sniff wireless keyboard and mouse packets on 2.4 GHz using an external nRF24L01+ radio module."
pack: extra
category: "GPIO"
appid: "nrf24_sniffer_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms"]
---
# Sniffer MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Sniff wireless keyboard and mouse packets on 2.4 GHz using an external nRF24L01+ radio module.

![Sniffer MS screenshot on Flipper Zero](/pack/screens/nrf24_sniffer_ms.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24_sniffer_ms.fap` |
| **Author** | bolknote |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/hangman) |

## How to use

- Connect an nRF24L01+ module to Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) and `B2` (pin 6).
- Open `Apps → GPIO → NRF24 → Sniffer MS` to capture 2.4 GHz wireless keyboard and mouse packets.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/hangman)
- [← All Pack Apps](/apps/pack/)
