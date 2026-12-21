---
title: "Tesla Mod"
description: "Alat za Tesla CAN sabirnicu — zaobilaženje regionalnog ograničenja za FSD, uklanjanje upozorenja za volan (nag killer), BMS nadzorna ploča i više. Zahtijeva CAN dodatak."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Alat za Tesla CAN sabirnicu — zaobilaženje regionalnog ograničenja za FSD, uklanjanje upozorenja za volan (nag killer), BMS nadzorna ploča i više. Zahtijeva CAN dodatak.

![Snimka zaslona aplikacije Tesla Mod na Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Autor** | hypery11 |
| **Verzija** | `2.16.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite CAN Add-On ploču na Flipper GPIO (`A4`, `A6`, `A7`, `B3`) i povežite je s CAN sabirnicom vozila Tesla (Model 3/Y/S/X).
- Otvorite `Apps → GPIO → Tesla Mod` i odaberite `HW3`, `HW4 (FSD V14)` ili Legacy (`HW1`/`HW2`), ili pustite da `0x398` automatski prepozna hardver.
- Koristite BMS nadzornu ploču uživo, dijagnostiku, uklanjanje upozorenja (nag killer), prekidače vozila (`Hazard Lights`, `Auto Wipers Off`) ili `TLSSC Restore` (`0x331`).
- Napomena: FSD značajke zahtijevaju aktivno Tesla FSD ovlaštenje (ostali alati ne), a CAN izmjene nose rizik blokade na razini VIN-a; snimke se spremaju u `/ext/apps_data/tesla_mod/captures`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/hypery11/flipper-tesla-fsd)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
