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

- Spojite modul nRF24L01+ na Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) i `B2` (pin 6).
- Otvorite `Apps → GPIO → NRF24 → NRF24 Tool` i odaberite `Reception`, `Emission`, `Sniffer` ili `Bad Mouse`.
- Popisi adresa, postavke i RX/TX zapisi nalaze se u `/ext/apps_data/nrf24tool/`; `Bad Mouse` koristi `.txt` skripte i `.kl` rasporede iz `/ext/badusb`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/OuinOuin74/nrf24tool)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
