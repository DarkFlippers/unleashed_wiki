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

![Marauder GUI screenshot on Flipper Zero](/pack/screens/marauder_gui.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire an ESP32 Marauder board to Flipper UART (`TX` pin 13 → Marauder `RX`, `RX` pin 14 → Marauder `TX`, common `GND`; `3.3V` logic at `115200` baud, no level shifter; `5V` pin 1 if powering the board).
- Open `Apps → GPIO → ESP32 → Marauder GUI` to control Marauder's serial CLI via Flipper menus without typing commands.
- Run AP scans with multi-target `Select APs`, Wi-Fi attacks (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi Spam, serial Evil Portal/Karma, 7 BLE spam modes, and AirTag finder/spoof.
- Use 10 live detectors (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, Meta glasses, BLE skimmer, Flock camera) and the built-in `.pcap` viewer; data saves in `/ext/apps_data/marauder_gui`.

## Pack notes

Menu driven ESP32 Marauder companion - PCAP capture to SD card with a saved .pcap viewer, PMKID options, GPS, Recon and Tools menus.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← All Pack Apps](/apps/pack/)
