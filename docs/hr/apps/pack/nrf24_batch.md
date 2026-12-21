---
title: "NRF24 Batch"
description: "Skupno izvršavanje nRF24L01+ naredbi za skeniranje, osluškivanje i ubacivanje paketa iz skripti pohranjenih na SD kartici."
pack: extra
category: "GPIO"
appid: "nrf24_batch"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch"]
---
# NRF24 Batch

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_batch.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Skupno izvršavanje nRF24L01+ naredbi za skeniranje, osluškivanje i ubacivanje paketa iz skripti pohranjenih na SD kartici.

![Snimka zaslona aplikacije NRF24 Batch na Flipper Zero](/pack/screens/nrf24_batch.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24_batch.fap` |
| **Autor** | bolknote |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/hangman) |

## Kako koristiti

- Spojite modul nRF24L01+ na Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6) i 5V (pin 1) ako je potrebno.
- Spremite `.txt` skupne skripte naredbi u `/ext/nrf24batch`.
- Otvorite `Apps → GPIO → NRF24 → NRF24 Batch` i odaberite skriptu za izvršavanje automatiziranih koraka skeniranja, prisluškivanja ili ubacivanja.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch)
- [Flipper Lab katalog](https://lab.flipper.net/apps/hangman)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
