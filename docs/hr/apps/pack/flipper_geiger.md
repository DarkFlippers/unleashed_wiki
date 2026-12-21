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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/nmrr/flipperzero-geigercounter" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite vanjsku pločicu Geigerovog brojača J305 na `5V` (pin 1), `GND` i impulsni ulaz `A7` (pin 2); premosnikom spojite `A4` na `A7` za testiranje aplikacije bez Geiger pločice.
- Otvorite `Apps → GPIO → Sensors → [J305] Geiger Counter` za prikaz očitanja uživo, automatski skaliranih grafova i više razina zumiranja; vremenski označeni zapisi spremaju se kao `/ext/geiger-*.csv`.
- Cijev J305 detektira samo beta i gama zrake (ne alfa zrake); očitanja `Sv`/`Rad` koriste faktor pretvorbe gama zračenja `0.0081` i približna su.

## Napomene paketa

radi s vanjskim modulom!

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/nmrr/flipperzero-geigercounter)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipper_geiger)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
