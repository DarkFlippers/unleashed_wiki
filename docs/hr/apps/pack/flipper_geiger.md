---
title: "[J305] Geiger Counter"
description: "Radi s Geigerovom cijevi J305 na vanjskoj ploči."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Radi s Geigerovom cijevi J305 na vanjskoj ploči.

![Snimka zaslona aplikacije [J305] Geiger Counter na Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Autor** | @nmrr |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Kako koristiti

- Spojite vanjsku ploču Geigerovog brojača J305 na `5V` (pin 1), `GND` i impulsni ulaz `A7` (pin 2).
- Otvorite `Apps → GPIO → Sensors → [J305] Geiger Counter` za prikaz očitanja uživo; vremenski označeni zapisi spremaju se kao `/ext/geiger-*.csv`.

## Napomene paketa

radi s vanjskim modulom!

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/nmrr/flipperzero-geigercounter)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipper_geiger)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
