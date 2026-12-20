---
title: "Cross Remote"
description: "Jednim pritiskom šalje više naredbi."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Infracrveno</span>
</div>

Jednim pritiskom šalje više naredbi.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/xremote.fap` |
| **Autor** | Leedave |
| **Verzija** | `3.5` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Otvorite `Apps → Infrared → Cross Remote` i odaberite `New Command Chain` za izradu višestupanjske makronaredbe.
- Dodajte korake `Infrared` (`.ir` iz `/ext/infrared`), `SubGhz` (`.sub`) i `Pause`, podesite `Set Timing` i kliknite `Save`.
- Koristite `Run Saved Command` ili `Edit / Delete Command` za pokretanje ili upravljanje makronaredbama u `/ext/apps_data/xremote`.
- Podržava 5V GPIO (`pin 1`) napajanje pri odašiljanju putem vanjskih IR ili Sub-GHz modula.

## Napomene paketa

Makro daljinski s jednim klikom: šalje više IR/Sub-GHz naredbi.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/leedave/flipper-zero-cross-remote)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
