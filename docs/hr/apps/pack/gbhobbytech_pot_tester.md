---
title: "Pot Tester"
description: "Ispituje pasivne potenciometre i analizira njihov električni odziv."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Ispituje pasivne potenciometre i analizira njihov električni odziv.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autor** | Enlighten Tech |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite pasivni potenciometar na Flipper `B2` (pin 6, pull-up), `C3` (pin 7, ADC) i GND.
- Otvorite `Apps → GPIO → Testers → Pot Tester` za prikaz položaja uživo, pokretanje analize u 3 prolaza te prepoznavanje otpora i karakteristike.
- Kalibrirajte pomoću referentnog otpornika; podaci kalibracije spremaju se u `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Napomene paketa

Tester pasivnih potenciometara (PB2 pull-up + PC3 ADC) — prikaz položaja uživo, analiza u 3 prolaza, prepoznavanje otpora i karakteristike (taper) te kalibracija referentnog otpornika.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/gbhobbytech/flipper-pot-tester)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
