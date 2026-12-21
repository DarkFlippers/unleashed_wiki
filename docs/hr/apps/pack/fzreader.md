---
title: "FZReader"
description: "Čitač e-knjiga za EPUB datoteke."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati</span>
</div>

Čitač e-knjiga za EPUB datoteke.

![Snimka zaslona aplikacije FZReader na Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Putanja na SD kartici** | `/ext/apps/Tools/fzreader.fap` |
| **Autor** | @leptopt1los |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/fzreader) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Postavite nešifrirane `.epub` knjige na SD karticu, zatim otvorite `Apps → Tools → FZReader` i izaberite knjigu (podržava latinicu i ćirilicu; bez ZIP64, slika ili tabličnog prijeloma).
- Kontrole čitanja: `Left`/`Right` okreće stranice, držanje `Up`/`Down` mijenja veličinu fonta, `OK` otvara informacije o knjizi i skok na stranicu, `Back` bira drugu knjigu, a držanje `Back` sprema poziciju i izlazi.
- Na zaslonu informacija/skoka kratko pritisnite `Left`/`Right` za pomak od 1 stranice ili držite za ubrzanje (`1`→`2`→`4`→...→`64` stranice), pritisnite `OK` za skok, `Back` za odustajanje ili držite `Back` za spremanje i izlaz.
- Pozicija čitanja i veličina fonta spremaju se u `/ext/apps_data/fzreader/state.txt` te se zadnja knjiga automatski ponovno otvara ako joj putanja i veličina datoteke i dalje odgovaraju.

## Napomene paketa

Čitač EPUB knjiga — ćirilica i latinica, podesiva veličina fonta, skok na poglavlje/stranicu, spremanje i vraćanje položaja čitanja.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Leptopt1los/fzreader)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Flipper Lab katalog](https://lab.flipper.net/apps/fzreader)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
