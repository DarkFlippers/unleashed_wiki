---
title: "POCSAG Pager"
description: "Primanje i slanje POCSAG 512/1200/2400 poruka na frekvencijama koje podržava CC1101."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Primanje i slanje POCSAG 512/1200/2400 poruka na frekvencijama koje podržava CC1101.

![Snimka zaslona aplikacije POCSAG Pager na Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Autor** | @xMasterX & @Shmuma |
| **Verzija** | `2.0` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/pocsag_pager) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → POCSAG Pager` za dekodiranje POCSAG signala od `512`/`1200`/`2400` bauda (2FSK, devijacija 9.5 kHz; zadano DAPNET `439.9875 MHz`) ili prilagodite `Frequency` i `Hopping` (unutarnji ili vanjski CC1101).
- Za odašiljanje postavite `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity` i `Text`, zatim odaberite `>> Send Message <<`.
- Spremite ili učitajte `.txt` predloške u `/ext/apps_data/pocsag_pager/presets` putem `Presets (SD)` i `[+] Save Current`.
- Dodajte prilagođene RX frekvencije stvaranjem datoteke `/ext/pocsag/settings.txt` s odkomentiranim 9-znamenkastim retcima poput `Frequency: 433000000` (dodaju se na kraj birača frekvencija).

## Napomene paketa

Poboljšani dekoder autora htotoo.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xMasterX/flipper-pager)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Flipper Lab katalog](https://lab.flipper.net/apps/pocsag_pager)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
