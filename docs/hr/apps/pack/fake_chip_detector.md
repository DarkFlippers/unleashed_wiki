---
title: "Fake Chip Detector"
description: "Provjerite je li I2C senzor doista čip pod kojim je prodan prije nego što ga zalemite."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Provjerite je li I2C senzor doista čip pod kojim je prodan prije nego što ga zalemite.

![Snimka zaslona aplikacije Fake Chip Detector na Flipper Zero](/pack/screens/fake_chip_detector.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Autor** | hleserg |
| **Verzija** | `0.13` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite I2C senzor (samo `3.3V`, najprije masu): pin 8 → `GND`, pin 9 → `3V3`, pin 15 → `SDA`, pin 16 → `SCL`; `How to wire` prikazuje linije spajanja uživo i otkriva pogrešno spojene `SDA` pull-up otpornike na drugim pinovima.
- Otvorite `Apps → GPIO → Programmers → Fake Chip Detector` i pokrenite `Scan I2C bus` ili `Scan 1-Wire` za prepoznavanje 82 podržana čipa po ID registru i opisu namjene (npr. BMP280 vs BME280, MPU6500 vs MPU9250).
- Pokrenite `Live tests` (uključujući prilagođene testove sa SD kartice) kako biste provjerili stvarni rad senzora i generirali izvješće o provjeri na zaslonu.
- Koristite `UART self-test` i `Settings` za podešavanje brzine ispitivanja, obavijesti i automatskog zapisivanja dnevnika.

## Napomene paketa

Čita tvornički ID registar I2C senzora kako bi utvrdio je li čip originalan.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/hleserg/flipper-fake-chip-detector)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
