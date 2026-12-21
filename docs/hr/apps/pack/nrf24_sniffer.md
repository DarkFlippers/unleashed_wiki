---
title: "[NRF24] Sniffer"
description: "Hvata adrese za korištenje s aplikacijom NRF24 Mouse Jacker pri izvođenju MouseJack napada."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Hvata adrese za korištenje s aplikacijom NRF24 Mouse Jacker pri izvođenju MouseJack napada.

![Snimka zaslona aplikacije [NRF24] Sniffer na Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Autor** | @mothball187 & @xMasterX |
| **Verzija** | `1.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Povežite NRF24 modul putem SPI-a (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) uz `B2` (pin 6) i napajanje.
- Otvorite `Apps → GPIO → NRF24 → [NRF24] Sniffer` za hvatanje adresa obližnjih bežičnih perifernih uređaja za `[NRF24] Mouse Jacker`.
- Provjerite `/ext/nrfsniff` za podatke koje je aplikacija snimila na SD karticu.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/gpio/nrf24)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
