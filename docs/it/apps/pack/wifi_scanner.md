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

![Screenshot di [WiFi] Scanner su Flipper Zero](/pack/screens/wifi_scanner.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un ESP8266 (es. Wemos D1 Mini, consigliato) o un ESP32 con firmware WiFi Scanner via UART (`TX` pin 13 / `RX` pin 14) e `5V` (`pin 1`).
- Apri `Apps → GPIO → ESP32 → [WiFi] Scanner` e usa `Up`/`Down` nella lista di scansione per sfogliare gli access point vicini.
- Premi brevemente `OK` per entrare in modalità monitor e localizzare un AP specifico, tieni `OK` per ripetere la scansione o premi `Back` per uscire.
- In modalità monitor tieni `OK` per rieseguire la scansione, premi brevemente `Back` per tornare alla lista o tieni `Back` per uscire.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/gpio/esp32)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
