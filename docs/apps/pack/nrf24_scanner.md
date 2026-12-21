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

![NRF24 Scanner screenshot on Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Author** | vad7 |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire an nRF24L01+ module to Flipper GPIO: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (leave IRQ unconnected; add a 3.3–10 µF capacitor across VCC/GND if unstable).
- Open `Apps → GPIO → NRF24 → NRF24 Scanner`; it starts in `sniff` mode searching for valid Enhanced ShockBurst or raw packets (max 23-byte RAW payload).
- Use `Up`/`Down` to navigate menus, `Left`/`Right` to adjust settings (1/2-byte CRC, ESB, min payload) or list view, short `OK` to select mode, and long `OK` for secondary actions.
- Detected addresses and logs are saved as `.txt` files in `/ext/nrf24scan` and can be resent.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/vad7/nrf24scan)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← All Pack Apps](/apps/pack/)
