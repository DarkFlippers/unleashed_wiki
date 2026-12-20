---
title: "FN Tester"
description: "Tester fiskalnih memorija (FN/FN-M) ruskih registar-blagajni."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tester fiskalnih memorija (FN/FN-M) ruskih registar-blagajni.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autor** | Igor Danilov |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/fn_test) |

## Kako koristiti

- Otvorite `Apps → GPIO → Testers → FN Tester` i slijedite shemu spajanja na zaslonu za povezivanje fiskalnog pogona FN/FN-M putem UART-a (`TX` 13 / `RX` 14) ili LPUART-a (`C0`/`C1`).
- Pregledajte identitet uređaja, fiskalni status i brojače životnog vijeka na zaslonu; postavke se spremaju u `/ext/apps_data/fn_test/settings.txt`.

## Napomene paketa

Stolni tester fiskalnih memorija (FN/FN-M) ruskih blagajni putem UART-a — identitet, fiskalni status, brojači životnog vijeka i shema spajanja na zaslonu.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/polarikus/flipper-zero_fn_tester)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Flipper Lab katalog](https://lab.flipper.net/apps/fn_test)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
