---
title: "DCF77 Transmitter"
description: "Laboratorij za emulaciju radio-satova s podrškom za DCF77, MSF, WWVB, JJY i druge protokole, uz brojne alate za otklanjanje pogrešaka."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati / Clocks</span>
</div>

Laboratorij za emulaciju radio-satova s podrškom za DCF77, MSF, WWVB, JJY i druge protokole, uz brojne alate za otklanjanje pogrešaka.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Podmapa** | `Clocks` |
| **Putanja na SD kartici** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Autor** | @arha |
| **Verzija** | `2.0` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/dcf77) |

## Kako koristiti

- Otvorite `Apps → Tools → Clocks → DCF77 Transmitter`, odaberite vremenski signal (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` ili `HBG`) u `Signal & LF` i pritisnite `Start`.
- Koristite `Advanced` za podešavanje opcija `Time warp` (pauza, unatrag ili promjena brzine vremena), `Tx Ratio` ili prilagođene LF frekvencije (`20–200 kHz`).
- Omogućite `SubGHz` ili `Debug` izlaze (podesivi GPIO baseband/RF, LED, zujalica); postavke se spremaju u `/ext/apps_data/dcf77`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/arha/flipper-dcf77)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Flipper Lab katalog](https://lab.flipper.net/apps/dcf77)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
