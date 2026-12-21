---
title: "[NMEA] GPS"
description: "Radi s GPS modulima putem UART sučelja koristeći NMEA protokol."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Radi s GPS modulima putem UART sučelja koristeći NMEA protokol.

![Snimka zaslona aplikacije [NMEA] GPS na Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `GPS` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Autor** | @ezod & @xMasterX |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/gps_nmea) |

## Kako koristiti

- Spojite NMEA 0183 GPS modul na `3.3V` (pin 9), `GND` (pin 11), `TX` (pin 13) i `RX` (pin 14), zatim otvorite `Apps → GPIO → GPS → [NMEA] GPS`.
- Dugo pritisnite `Up` za izmjenu brzine prijenosa (`4800`–`115200`, zadano `9600`) i dugo pritisnite `Right` za prebacivanje brzine između čvorova i km/h.
- Pritisnite `OK` za uključivanje ili isključivanje stalnog pozadinskog osvjetljenja te dugo pritisnite `Back` za izlaz.

## Napomene paketa

radi s modulom `NMEA 0183` putem UART-a (pinovi 13TX, 14RX, GND na Flipperu).

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/gpio/gps)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/ezod/flipperzero-gps)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Flipper Lab katalog](https://lab.flipper.net/apps/gps_nmea)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
