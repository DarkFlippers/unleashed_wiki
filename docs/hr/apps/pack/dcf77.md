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

![Snimka zaslona aplikacije DCF77 Transmitter na Flipper Zero](/pack/screens/dcf77.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Clocks → DCF77 Transmitter`, odaberite protokol (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` ili `HBG`) pod `Signal & LF` i odaberite `Start`.
- Koristite `Advanced` za `Time warp` (pauza, unatrag ili skaliranje minuta po stvarnoj sekundi), `Tx Ratio` (`x/y` okvira za simulaciju slabog prijma) ili prilagođenu LF frekvenciju (`20–200 kHz`).
- Unutarnji LF domet na `77.5 kHz` vrlo je slab; pokušajte s `125 kHz` (rezonantna frekvencija Flippera) blizu sata ili spojite ugođenu feritnu antenu/tranzistorski sklop na GPIO RF izlaz.
- Uključite `SubGHz` (čujno na ručnom radiju) ili `Debug` izlaze (podesivi GPIO baseband/RF, LED, zujalica); postavke se spremaju u `/ext/apps_data/dcf77`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/arha/flipper-dcf77)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Flipper Lab katalog](https://lab.flipper.net/apps/dcf77)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
