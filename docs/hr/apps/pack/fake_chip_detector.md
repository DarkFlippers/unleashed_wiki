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

- Spojite I2C senzor (prvo masu, isključivo 3.3V): pin 8 → GND, pin 9 → 3V3, pin 15 → SDA, pin 16 → SCL.
- Otvorite `Apps → GPIO → Programmers → Fake Chip Detector` i odaberite `Scan I2C bus` ili `Scan 1-Wire` (upute pogledajte u `How to wire`).
- Koristite `Live tests`, `UART self-test` i `Settings` za podešavanje brzine ispitivanja, obavijesti i automatskog spremanja zapisa.

## Napomene paketa

Čita tvornički ID registar I2C senzora kako bi utvrdio je li čip originalan.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/hleserg/flipper-fake-chip-detector)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
