---
title: "[ESP8266] Deauther"
description: "Interfaccia per il modulo DSTIKE Deauther, basato su ESP8266."
pack: base
category: "GPIO"
appid: "esp8266_deauther"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth"]
---
# [ESP8266] Deauther

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_deauther.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Interfaccia per il modulo DSTIKE Deauther, basato su ESP8266.

![Screenshot di [ESP8266] Deauther su Flipper Zero](/pack/screens/esp8266_deauther.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP8266` |
| **Percorso SD** | `/ext/apps/GPIO/ESP8266/esp8266_deauther.fap` |
| **Autore** | @SequoiaSan & @xMasterX |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda DSTIKE Deauther o un Wemos D1 Mini (con il `.bin` companion ESP8266 flashato) alla UART di Flipper (`TX` 13 / `RX` 14) e a `5V` (pin 1).
- Apri `Apps → GPIO → ESP8266 → [ESP8266] Deauther` per scansionare le reti Wi-Fi ed eseguire comandi di deauth.
- Controlli: `Up`/`Down` scorrono le liste (tieni premuto per scorrimento continuo), `OK` seleziona, `Back` torna al menu precedente e la pressione prolungata di `Back` chiude l'app.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/gpio/esp32)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
