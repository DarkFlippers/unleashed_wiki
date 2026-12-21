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

![Snimka zaslona aplikacije Cross Remote na Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/xremote.fap` |
| **Autor** | Leedave |
| **Verzija** | `3.5` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Infrared → Cross Remote`, odaberite `New Command Chain` i povežite korake `Infrared` (`.ir` iz `/ext/infrared`), `SubGhz` (`.sub`) i `Pause`.
- Pokrećite ili upravljajte spremljenim lancima u `/ext/apps_data/xremote` putem `Run Saved Command` ili `Edit / Delete Command`.
- Konfigurirajte `IR time ms`, `SubG. time ms` (samo kodirani signali; RAW se reproducira u cijelosti), `Loop transmit`, `LED FX` i `External IR & 5V on GPIO` (`pin 1`) u postavkama.
- Upozorenje: premještanje, preimenovanje ili brisanje referenciranih `.sub` datoteka prekida Sub-GHz korake u postojećim lancima naredbi.

## Napomene paketa

Makro daljinski s jednim klikom: šalje više IR/Sub-GHz naredbi.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/leedave/flipper-zero-cross-remote)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
