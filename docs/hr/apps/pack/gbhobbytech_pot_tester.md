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

![Snimka zaslona aplikacije Pot Tester na Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autor** | Enlighten Tech |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite izolirani potenciometar bez napajanja na pin `6` (`PB2`, vanjski/VCC), pin `7` (`PC3`, klizač) i pin `8` (`GND`, vanjski/GND) — nikada ne dovodite vanjski napon niti spajajte napajane/digitalne module.
- Otvorite `Apps → GPIO → Testers → Pot Tester` i dvaput pritisnite `OK` u glavnom izborniku za vodič za ožičenje (`Left`/`Right` lista pomoć).
- Odaberite `Live Test` (snima krajnje položaje, poziciju/ADC uživo; držite `OK` za ponovnu kalibraciju), `Sweep Analysis` (3 ravnomjerna pomaka od 3–5 s za otkrivanje sumnjivih zona) ili `Identify Pot` (krajnji položaji + sredina za otpor/karakteristiku).
- Za `Calibration` uklonite potenciometar, spojite otpornik od `4.7`, `10`, `22` ili `47 kΩ` između spojenih pinova `6`+`7` i pina `8` te snimite; sprema se u `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Napomene paketa

Tester pasivnih potenciometara (PB2 pull-up + PC3 ADC) — prikaz položaja uživo, analiza u 3 prolaza, prepoznavanje otpora i karakteristike (taper) te kalibracija referentnog otpornika.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/gbhobbytech/flipper-pot-tester)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
