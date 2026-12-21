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

![Channel Scanner screenshot on Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `NRF24` |
| **SD path** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Author** | htotoo |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/nrf24channelscanner) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire an nRF24L01+ module: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ unconnected; add a 3.3–10 µF cap across VCC/GND if flaky).
- Open `Apps → GPIO → NRF24 → Channel Scanner`, short-press `OK` to start/stop a sweep, or long-press `OK` for an infinite scan until stopped.
- When stopped, press `Left`/`Right` to inspect channel frequencies (short press steps 1, long press steps 10); use `Up`/`Down` to change channel dwell time (suggested `150 us`).
- Long-press `Back` to exit.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/htotoo/NRF24ChannelScanner)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/nrf24channelscanner)
- [← All Pack Apps](/apps/pack/)
