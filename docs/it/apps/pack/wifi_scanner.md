---
title: "[WiFi] Scanner"
description: "Interfaccia per modulo scanner Wi-Fi basato su ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Interfaccia per modulo scanner Wi-Fi basato su ESP8266.

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Autore** | @SequoiaSan & @xMasterX |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un modulo scanner WiFi ESP8266 compatibile via UART (`TX 13` / `RX 14`) e `5V` GPIO (pin 1).
- Apri `Apps → GPIO → ESP32 → [WiFi] Scanner` per rilevare e visualizzare le reti wireless nelle vicinanze.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/gpio/esp32)

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
