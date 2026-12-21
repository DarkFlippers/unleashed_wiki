---
title: "TagTinker"
description: "Edukativni alat za proučavanje elektroničkih oznaka cijena (ESL) na vlastitom hardveru."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Infracrveno</span>
</div>

Edukativni alat za proučavanje elektroničkih oznaka cijena (ESL) na vlastitom hardveru.

![Snimka zaslona aplikacije TagTinker na Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/tagtinker.fap` |
| **Autor** | i12bp8 |
| **Verzija** | `2.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Infrared → TagTinker` za slanje IR naredbi (`Change Page`, `Diagnostic Page`) ili ditheringom obrađenih `.bmp` slika (putem web alata za pripremu slika) na vlastite IR elektroničke cijene (ESL).
- Postavite `Page`, `Duration`/`Forever` i `Repeats`, zatim odaberite `>> Transmit <<`; konfigurirajte `Width`, `Height` i `Color` (`>> Save <<`, sprema se u `/ext/apps_data/tagtinker`).
- Rade samo infracrvene ESL oznake koje odgovaraju znamenkama 13–16 u 17-znakovnom barkodu (2.4 GHz RF oznake poput VUSION/Hanshow nisu podržane; `+ Scan NFC` ne može razlikovati IR od RF).
- Upozorenje: mnoge IR ESL oznake pohranjuju firmver i adresu u privremeni RAM — vađenje ili pražnjenje baterije može trajno obrisati oznaku.
- Po želji spojite UART prateći modul na `TX` (`pin 13`) / `RX` (`pin 14`).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/i12bp8/TagTinker)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
