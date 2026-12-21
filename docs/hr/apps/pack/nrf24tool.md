---
title: "NRF24 Tool"
description: "Pomoćna aplikacija za nRF24L01+."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Pomoćna aplikacija za nRF24L01+.

![Snimka zaslona aplikacije NRF24 Tool na Flipper Zero](/pack/screens/nrf24tool.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Autor** | S. Terrier |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/OuinOuin74/nrf24tool" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite modul nRF24L01+ na Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) i `B2` (pin 6), zatim otvorite `Apps → GPIO → NRF24 → NRF24 Tool`.
- Koristite `Emission` (TX) za slanje prilagođenih paketa u heksadecimalnom, ASCII ili serijskom obliku iz tekstualne datoteke uz zapisivanje, te `Reception` (RX) za hvatanje paketa (`OK` prebacuje hex/ASCII prikaz).
- Koristite `Sniffer` za pasivno otkrivanje i spremanje adresa Unifying prijamnika, zatim pokrenite `Bad Mouse` za ubrizgavanje tipkovničkih skripti.
- Popisi adresa, postavke i RX/TX zapisi spremaju se u `/ext/apps_data/nrf24tool/`; `Bad Mouse` koristi `.txt` skripte i `.kl` rasporede iz `/ext/badusb`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/OuinOuin74/nrf24tool)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
