---
title: "Restaurant Pager Trigger"
description: "Aktivirajte restoranske dojavljivače metodom grube sile (brute force), korisno za provjeru ispravnosti uređaja."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Aktivirajte restoranske dojavljivače metodom grube sile (brute force), korisno za provjeru ispravnosti uređaja.

![Snimka zaslona aplikacije Restaurant Pager Trigger na Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Autor** | leedave |
| **Verzija** | `1.3` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Restaurant Pager Trigger`; u `Settings` odaberite jedan `Pager Type:`, `Signal Repeat` (`1`–`10`; `0` ne šalje ništa), `First/Last Station` (preporučeno ≤10) i `First/Last Pager` (obično `0`–`31`).
- Odaberite `Send Data` za odašiljanje okidača kroz zadani raspon (`5V` GPIO pin 1 podržan za vanjske RF ploče); trepćući žuti LED = generiranje kodova, trepćući ljubičasti LED = odašiljanje.
- Održavajte raspone postaja i dojavljivača malima kako generirani signali ne bi iscrpili RAM; podaci aplikacije i `.sub` datoteke pohranjuju se u `/ext/apps_data/meal_pager` i `/ext/subghz`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/leedave/flipper-zero-meal-pager)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
