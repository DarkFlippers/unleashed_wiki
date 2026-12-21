---
title: "Pwnpal"
description: "A full pwnagotchi on your Flipper + ESP32: befriends other pwnagotchis over pwngrid, captures WPA/WPA2 handshakes & PMKIDs, de-cloaks hidden SSIDs, GPS wardrives, and grows a persona. Authorized use only; capture/deauth ship off behind a consent gate."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

A full pwnagotchi on your Flipper + ESP32: befriends other pwnagotchis over pwngrid, captures WPA/WPA2 handshakes & PMKIDs, de-cloaks hidden SSIDs, GPS wardrives, and grows a persona. Authorized use only; capture/deauth ship off behind a consent gate.

![Pwnpal screenshot on Flipper Zero](/pack/screens/pwnpal.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Author** | mrq1911 |
| **Version** | `3.0.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Attach an ESP32 Wi-Fi board flashed with the pwnpal Marauder fork (e.g. Feberis Pro or compatible ESP32/S2/S3) over UART (`TX` 13 / `RX` 14) and `5V` (pin 1).
- Open `Apps → GPIO → ESP32 → Pwnpal` to broadcast/sniff pwngrid peers, browse APs with signal bars and map QRs, and choose `Wardrive` (PMKID-only), `Roam`, `Siege`, or `Auto` modes.
- Opt-in association (PMKID), targeted deauth (handshakes), and hidden ESSID de-cloaking stay behind a consent gate (authorized use only); enable battery-saver duty cycling if needed.
- Captures save under `/ext/apps_data/pwnpal/` as per-BSSID `.pcap` files (ready for hashcat `-m 22000`) and WiGLE-compatible `wardrive.csv` GPS logs.

## Pack notes

A full pwnagotchi on Flipper + ESP32 - befriends other pwnagotchis over pwngrid, captures WPA/WPA2 handshakes & PMKIDs, de-cloaks hidden SSIDs and GPS wardrives.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/mrq1911/pwnpal)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← All Pack Apps](/apps/pack/)
