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

- Attach a compatible ESP32 board over UART (`TX` 13 / `RX` 14) and 5V (pin 1).
- Open `Apps → GPIO → ESP32 → Pwnpal` to scan APs, interact with pwngrid peers, and log GPS wardriving sessions.
- Handshake/PMKID capture and deauth stay disabled behind a consent gate (authorized use only); `.pcap` and CSV logs save in `/ext/apps_data/pwnpal/`.

## Pack notes

A full pwnagotchi on Flipper + ESP32 - befriends other pwnagotchis over pwngrid, captures WPA/WPA2 handshakes & PMKIDs, de-cloaks hidden SSIDs and GPS wardrives.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/mrq1911/pwnpal)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← All Pack Apps](/apps/pack/)
