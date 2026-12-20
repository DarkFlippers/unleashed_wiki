---
title: "Logic Analyzer"
description: "Koristite Flipper kao Openbench Logic Sniffer (OLS) logički analizator u programu PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Koristite Flipper kao Openbench Logic Sniffer (OLS) logički analizator u programu PulseView.

![Snimka zaslona aplikacije Logic Analyzer na Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Autor** | @g3gg0 |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Kako koristiti

- Spojite do 8 digitalnih kanala (`C0` kao kanal 0, `C1` kao kanal 1, sve do `A7` kao kanala 7) i povežite Flipper s računalom putem USB-a.
- Otvorite `Apps → GPIO → Testers → Logic Analyzer`, zatim dodajte uređaj `Openbench Logic Sniffer (ols)` u programu PulseView na drugom serijskom portu Flippera.
- Pokrenite jednokratno snimanje (do 16.384 uzorka) u PulseViewu; po potrebi ponovno otvorite prozor za snimanje između mjerenja.

## Napomene paketa

Upute za korištenje.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/g3gg0/flipper-logic_analyzer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Flipper Lab katalog](https://lab.flipper.net/apps/logic_analyzer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
