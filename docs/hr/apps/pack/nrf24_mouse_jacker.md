---
title: "[NRF24] Mouse Jacker"
description: "Radi zajedno s aplikacijom NRF24 Sniffer za izvođenje MouseJack napada."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Radi zajedno s aplikacijom NRF24 Sniffer za izvođenje MouseJack napada.

![Snimka zaslona aplikacije [NRF24] Mouse Jacker na Flipper Zero](/pack/screens/nrf24_mouse_jacker.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Autor** | @mothball187 & @xMasterX |
| **Verzija** | `1.2` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Povežite NRF24 modul putem SPI-a (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) uz `B2` (pin 6) i napajanje.
- Najprije uhvatite ciljne adrese pomoću `[NRF24] Sniffer` u `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Otvorite `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, odaberite ciljnu adresu i izaberite `.txt` skriptu iz `/ext/badusb`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
