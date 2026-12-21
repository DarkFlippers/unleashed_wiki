---
title: "ATM player"
description: "ATM glazbeni reproduktor iz igre Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Mediji / Players</span>
</div>

ATM glazbeni reproduktor iz igre Arduventure.

![Snimka zaslona aplikacije ATM player na Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Mediji |
| **Podmapa** | `Players` |
| **Putanja na SD kartici** | `/ext/apps/Media/Players/atm.fap` |
| **Autor** | @apfxtech |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Media → Players → ATM player` za reprodukciju 4-kanalnih ATMsynth chiptune skladbi.
- Postavite tekstualne `.atm` DSL datoteke u `/ext/apps_assets/ATM/`; reproduktor ih pri učitavanju prevodi u ATM bajtkod.
- Sintaksa zapisa koristi `ATM1`, neobavezni `NAME`, `ENTRY a b c d`, `TRACK ... ENDTRACK` i `END` (uz `#` komentare, `NOTE 0..63`, `DELAY`, petlje, tempo/glasnoću/vibrato i sirove bajtove `DB`).
- Koristite D-pad i `OK` za upravljanje reprodukcijom te pritisnite `Back` za izlaz.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/apfxtech/FlipperATM)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
