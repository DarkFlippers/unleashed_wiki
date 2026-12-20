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

- Collega una scheda ESP32 con firmware Marauder via UART (`TX` 13 / `RX` 14) e 5V (pin 1).
- Apri `Apps → GPIO → ESP32 → Marauder GUI` per accedere ai menu di attacchi Wi-Fi/BT, rilevatori, PMKID, Recon, GPS e Tools.
- Salva le catture `.pcap` sulla scheda SD e ispezionale nel visualizzatore `.pcap` integrato; i dati dell'app sono in `/ext/apps_data/marauder_gui`.

## Note del pacchetto

App companion a menu per ESP32 Marauder: cattura PCAP su scheda SD con visualizzatore .pcap salvati, opzioni PMKID, menu GPS, Recon e Tools.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
