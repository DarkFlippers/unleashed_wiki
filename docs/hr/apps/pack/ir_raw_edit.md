---
title: "IR RAW Edit"
description: "Otvorite infracrveni .ir signal, pregledajte njegov valni oblik, strelicama odaberite početak i kraj te spremite izrezani dio kao RAW signal."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Infracrveno</span>
</div>

Otvorite infracrveni .ir signal, pregledajte njegov valni oblik, strelicama odaberite početak i kraj te spremite izrezani dio kao RAW signal.

![Snimka zaslona aplikacije IR RAW Edit na Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Autor** | Lechnio |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/ir_raw_edit) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Infrared → IR RAW Edit` i odaberite `Select .ir file` iz `/ext/infrared` ili `Merge .ir signals` (samo analiza/uređivanje — nikada ne odašilje IR).
- Automatski pronalazi najdulji čisti okvir s oznakama `A`/`B`, prebacujući iz prikaza ovojnice (gustoća bridova) u stvarni pravokutni valni oblik pri zumiranju ispod ~`40 ms`, uz gornju preglednu traku.
- Držite `OK` za izbornik radnji: `Save` isječka A..B kao nove `.ir` datoteke, `Decode` okvira putem dekodera firmvera, izrezivanje srednjih segmenata ili poništavanje.
- Konfigurirajte `Normalize jitter`, `Merge gap` i `Repeat` u `Config` ili spojite tipke iz više `.ir` datoteka u jedan reproduktivan RAW signal.

## Napomene paketa

Skraćujte, izrezujte, poništavajte izmjene i spajajte spremljene .ir signale, normalizirajte jitter, dekodirajte odabir i spremite kao RAW ili parsirani signal.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Lechnio/IR-RAW-Edit)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ir_raw_edit)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
