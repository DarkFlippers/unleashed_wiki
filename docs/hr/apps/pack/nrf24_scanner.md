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

![Snimka zaslona aplikacije NRF24 Scanner na Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Autor** | vad7 |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite modul nRF24L01+ na Flipper GPIO: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ ostavite nespojen; dodajte kondenzator 3.3–10 µF između VCC/GND ako je nestabilan).
- Otvorite `Apps → GPIO → NRF24 → NRF24 Scanner`; pokreće se u načinu `sniff` tražeći valjane Enhanced ShockBurst ili sirove pakete (maksimalno 23 bajta RAW sadržaja).
- Koristite `Up`/`Down` za kretanje izbornicima, `Left`/`Right` za podešavanje postavki (1/2-bajtni CRC, ESB, min payload) ili prikaza popisa, kratak `OK` za odabir načina i dug `OK` za dodatne radnje.
- Otkrivene adrese i zapisi spremaju se kao `.txt` datoteke u `/ext/nrf24scan` i mogu se ponovno poslati.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/vad7/nrf24scan)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
