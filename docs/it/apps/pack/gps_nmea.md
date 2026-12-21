---
title: "[NMEA] GPS"
description: "Funziona con moduli GPS via UART utilizzando il protocollo NMEA."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Funziona con moduli GPS via UART utilizzando il protocollo NMEA.

![Screenshot di [NMEA] GPS su Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `GPS` |
| **Percorso SD** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Autore** | @ezod & @xMasterX |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/gps_nmea) |

## Come usarla

- Collega un modulo GPS NMEA 0183 a `3.3V` (pin 9), `GND` (pin 11), `TX` (pin 13) e `RX` (pin 14), quindi apri `Apps → GPIO → GPS → [NMEA] GPS`.
- Tieni premuto `Up` per cambiare baud rate (`4800`–`115200`, predefinito `9600`) e tieni premuto `Right` per alternare la velocità tra nodi e km/h.
- Premi `OK` per attivare/disattivare la retroilluminazione fissa e tieni premuto `Back` per uscire.

## Note del pacchetto

funziona con modulo `NMEA 0183` via UART (pin 13TX, 14RX, GND su Flipper).

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/gpio/gps)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/ezod/flipperzero-gps)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/gps_nmea)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
