---
title: "Channel Scanner"
description: "Skenira zauzetost 2,4 GHz frekvencijskog pojasa."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Skenira zauzetost 2,4 GHz frekvencijskog pojasa.

![Snimka zaslona aplikacije Channel Scanner na Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Autor** | htotoo |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/nrf24channelscanner) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite modul nRF24L01+: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ nespojen; dodajte kondenzator 3.3–10 µF između VCC/GND ako radi nestabilno).
- Otvorite `Apps → GPIO → NRF24 → Channel Scanner`, kratko pritisnite `OK` za pokretanje/zaustavljanje pretraživanja ili dugo pritisnite `OK` za beskonačno skeniranje do zaustavljanja.
- Kada je zaustavljeno, pritisnite `Left`/`Right` za pregled frekvencija kanala (kratak pritisak pomiče za 1, dug za 10); koristite `Up`/`Down` za promjenu vremena zadržavanja po kanalu (preporučeno `150 us`).
- Dugo pritisnite `Back` za izlaz.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/htotoo/NRF24ChannelScanner)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Flipper Lab katalog](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
