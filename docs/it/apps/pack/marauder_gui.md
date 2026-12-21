---
title: "Marauder GUI"
description: "App companion per ESP32 Marauder: attacchi Wi-Fi/BT, rilevatori e strumenti di rete via UART."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

App companion per ESP32 Marauder: attacchi Wi-Fi/BT, rilevatori e strumenti di rete via UART.

![Screenshot di Marauder GUI su Flipper Zero](/pack/screens/marauder_gui.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Autore** | mel4mi |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda ESP32 Marauder alla UART di Flipper (`TX` pin 13 → Marauder `RX`, `RX` pin 14 → Marauder `TX`, `GND` comune; logica `3.3V` a `115200` baud senza level shifter; `5V` pin 1 per alimentare la scheda).
- Apri `Apps → GPIO → ESP32 → Marauder GUI` per controllare la CLI seriale di Marauder tramite i menu di Flipper senza digitare comandi.
- Esegui scansioni AP con `Select APs` multi-target, attacchi Wi-Fi (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi Spam, Evil Portal/Karma seriale, 7 modalità BLE spam e AirTag finder/spoof.
- Usa i 10 rilevatori live (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, occhiali Meta, skimmer BLE, videocamere Flock) e il visualizzatore `.pcap` integrato; i dati vengono salvati in `/ext/apps_data/marauder_gui`.

## Note del pacchetto

App companion a menu per ESP32 Marauder: cattura PCAP su scheda SD con visualizzatore .pcap salvati, opzioni PMKID, menu GPS, Recon e Tools.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
