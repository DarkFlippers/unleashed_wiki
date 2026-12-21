---
title: "DCF77 Clock Spoof"
description: "Lažira DCF77 vremenski signal s odabranim vremenom putem RFID antene i GPIO pina A4."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati / Clocks</span>
</div>

Lažira DCF77 vremenski signal s odabranim vremenom putem RFID antene i GPIO pina A4.

![Snimka zaslona aplikacije DCF77 Clock Spoof na Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Podmapa** | `Clocks` |
| **Putanja na SD kartici** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Autor** | mdaskalov & Molodos |
| **Verzija** | `1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Clocks → DCF77 Clock Spoof`; postavite DCF77 sat unutar `50 cm` od RFID antene (sinkronizira se za 2–5 min) ili koristite `77.5 kHz` PWM na GPIO `A4` (pin 4).
- Zadane kontrole: `OK` uključuje/isključuje treptanje LED-a, `Up`/`Down` prebacuje između `CEST` (ljetno) i `CET` vremena, a `Left`/`Right` ulazi u način uređivanja.
- Kontrole u načinu uređivanja: `Left`/`Right` bira sate/minute/sekunde, `Up`/`Down` podešava vrijednost (prebacuje datum pri prelijevanju), `OK` sprema, a `Back` odbacuje promjene.
- Za GPIO `A4` izlaz spojite feritnu antenu preko otpornika od `330 Ω` i kondenzatora na `GND` (ili malu zujalicu/slušalicu); održavajte kratak domet za lokalno testiranje.

## Napomene paketa

fork projekta dcf77-clock-sync.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/molodos/dcf77-clock-spoof)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Flipper Lab katalog](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
