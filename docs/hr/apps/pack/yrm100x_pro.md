---
title: "YRM100X_PRO"
description: "Alat za čitanje, pisanje, kloniranje i obradu UHF RFID oznaka."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Alat za čitanje, pisanje, kloniranje i obradu UHF RFID oznaka.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UHF` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Autor** | @AlexeySmirnov74 |
| **Verzija** | `1.7` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/yrm100x_pro) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite YRM100/YRM100X UHF modul putem 5-žilnog USART-a (ukriženi `TX`/`RX` na `pin 13`/`14`, `VCC` na `pin 1` `5V`).
- Otvorite `Apps → GPIO → UHF → YRM100X_PRO`, podesite opcije čitača u `Configure` i pokrenite `Read (Single)`, `Read (Multi)`, `Read Full` ili `Read Forever`.
- Koristite `Get Info Bank on Tag`, `Check TAG Rewritable` i `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`) za pregled, uređivanje, zaključavanje, uništavanje ili selektivno kloniranje EPC, TID, User i Reserved banaka.
- Pokrenite `Test UMI Auto` za učenje reverzibilnih oznaka `PC3000`/`PC3400` za podržane TID modele; Clone provjerava veličine ciljnih banaka, potvrđuje zapise i vraća stanje u slučaju greške.

## Napomene paketa

Alat za čitanje, pisanje, kloniranje, zaključavanje i trajno onemogućavanje (kill) UHF RFID oznaka za modul YRM100X.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Flipper Lab katalog](https://lab.flipper.net/apps/yrm100x_pro)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
