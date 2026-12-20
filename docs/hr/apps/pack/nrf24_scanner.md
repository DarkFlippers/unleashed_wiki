---
title: "NRF24 Scanner"
description: "Skenira 2,4 GHz nRF24L01+ kanale radi otkrivanja aktivnih bežičnih uređaja i zapisivanja njihovih adresa."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Skenira 2,4 GHz nRF24L01+ kanale radi otkrivanja aktivnih bežičnih uređaja i zapisivanja njihovih adresa.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Autor** | vad7 |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite radijski modul nRF24L01+ na Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6) i po potrebi 5V (pin 1).
- Otvorite `Apps → GPIO → NRF24 → NRF24 Scanner` za pretraživanje 2.4 GHz kanala u potrazi za aktivnim nRF24 odašiljačima.
- Otkrivene adrese spremaju se kao `.txt` datoteke u `/ext/nrf24scan`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/vad7/nrf24scan)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
