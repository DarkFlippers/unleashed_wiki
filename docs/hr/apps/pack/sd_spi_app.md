---
title: "SD SPI"
description: "Upravljanje zaključavanjem SD kartica putem SPI sučelja."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Upravljanje zaključavanjem SD kartica putem SPI sučelja.

![Snimka zaslona aplikacije SD SPI na Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autor** | Gl1tchub |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite vanjski SD modul na Flipper SPI: `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Otvorite `Apps → GPIO → SD SPI` i pokrenite `SD Init` pri svakom spajanju kartice; provjerite da `R1` prikazuje `NO ERROR` u `SD Status` prije pokretanja CMD42 naredbi.
- Postavite `Password` i pokrenite `SD Lock` ili `SD Unlock`; `SD Force Erase` uklanja nepoznatu lozinku, ali trajno briše sve podatke na kartici.
- Nakon prvog spremanja lozinka se pohranjuje u `/ext/apps_data/sdspi/pwd.txt`, gdje se može urediti izvana radi korištenja znakova nedostupnih na tipkovnici Flippera.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
