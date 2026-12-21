---
title: "Sub-GHz Scheduler"
description: "Šalje pojedinačni ili ponavljajući Sub-GHz signal u zadanom vremenskom intervalu."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Šalje pojedinačni ili ponavljajući Sub-GHz signal u zadanom vremenskom intervalu.

![Snimka zaslona aplikacije Sub-GHz Scheduler na Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Autor** | Patrick Edwards |
| **Verzija** | `3.5` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/subghz_scheduler) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/shalebridge/flipper-subghz-scheduler" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Sub-GHz Scheduler` i odaberite `New Schedule` ili `Load Schedule` (`.sch` datoteke u `/ext/subghz_scheduler`).
- Odaberite `.sub` datoteku ili `.txt` popis i postavite `H:M:S` (`00:00:01`–`99:59:59`): `Left`/`Right` bira polje, `Up`/`Down` mijenja vrijednost, `OK` sprema, `Back` otkazuje.
- Postavite tempiranje (`Relative` od kraja do početka ili `Precise` od početka do početka), način (`Normal`/`Immediate`/`One-Shot`), broj TX slanja (`x1`–`x6`), kašnjenje (`0–1000 ms`, koraci po `50 ms`) i radio.
- Za `.txt` popise postavite `Step` na `All` ili `One` uz `Uniform`, `Per Line` (`00:00:00` grupira retke) ili dnevne `Time` (`HH:MM:SS`) rasporede.

## Napomene paketa

Prerada za podršku svim vrstama ključeva autora @xMasterX.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Flipper Lab katalog](https://lab.flipper.net/apps/subghz_scheduler)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
