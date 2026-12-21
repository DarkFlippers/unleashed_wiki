---
title: "Marauder GUI"
description: "Popratna aplikacija za ESP32 Marauder — Wi-Fi/BT napadi, detektori i mrežni alati putem UART-a."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Popratna aplikacija za ESP32 Marauder — Wi-Fi/BT napadi, detektori i mrežni alati putem UART-a.

![Snimka zaslona aplikacije Marauder GUI na Flipper Zero](/pack/screens/marauder_gui.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Autor** | mel4mi |
| **Verzija** | `1.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ESP32 Marauder ploču na Flipper UART (`TX` pin 13 → Marauder `RX`, `RX` pin 14 → Marauder `TX`, zajednički `GND`; `3.3V` logika na `115200` bauda bez pretvarača razine; `5V` pin 1 ako napajate ploču).
- Otvorite `Apps → GPIO → ESP32 → Marauder GUI` za upravljanje serijskim CLI-jem Maraudera putem izbornika Flippera bez tipkanja naredbi.
- Pokrećite skeniranje pristupnih točaka s višestrukim odabirom `Select APs`, Wi-Fi napade (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi Spam, serijski Evil Portal/Karma, 7 BLE spam načina i tražilo/spoof za AirTag.
- Koristite 10 detektora uživo (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, Meta naočale, BLE skimmer, Flock kamera) i ugrađeni `.pcap` preglednik; podaci se spremaju u `/ext/apps_data/marauder_gui`.

## Napomene paketa

Popratna aplikacija za ESP32 Marauder s izbornicima — hvatanje PCAP zapisa na SD karticu uz preglednik spremljenih .pcap datoteka, PMKID opcije, GPS, izbornici Recon i Tools.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
