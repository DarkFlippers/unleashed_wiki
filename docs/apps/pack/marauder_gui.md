---
title: "Marauder GUI"
description: "ESP32 Marauder companion app - WiFi/BT attacks, detectors and network tools over UART."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

ESP32 Marauder companion app - WiFi/BT attacks, detectors and network tools over UART.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Author** | mel4mi |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an ESP32 board flashed with Marauder firmware over UART (`TX` 13 / `RX` 14) and 5V (pin 1).
- Open `Apps → GPIO → ESP32 → Marauder GUI` to access Wi-Fi/BT attacks, detectors, PMKID, Recon, GPS, and Tools menus.
- Save `.pcap` captures to the SD card and inspect them in the built-in `.pcap` viewer; app data is in `/ext/apps_data/marauder_gui`.

## Pack notes

Menu driven ESP32 Marauder companion - PCAP capture to SD card with a saved .pcap viewer, PMKID options, GPS, Recon and Tools menus.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← All Pack Apps](/apps/pack/)
