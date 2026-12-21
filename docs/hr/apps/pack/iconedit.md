---
title: "IconEdit"
description: "Crtajte i uređujte 1-bitne pikselne ikone izravno na Flipper Zero i spremajte ih na SD karticu."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati / Editors</span>
</div>

Crtajte i uređujte 1-bitne pikselne ikone izravno na Flipper Zero i spremajte ih na SD karticu.

![Snimka zaslona aplikacije IconEdit na Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Podmapa** | `Editors` |
| **Putanja na SD kartici** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Autor** | Roberto De Feo |
| **Verzija** | `0.7.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/iconedit) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Editors → IconEdit` za izradu ili uređivanje statičnih i animiranih 1-bitnih ikona do `128×64` (pomično platno kada je >32 px) pomoću piksela, linija, krugova i pravokutnika.
- Upravljajte sličicama animacije (umetanje, dupliciranje, brisanje, brzina sličica) i pregledavajte reprodukciju s pauzom, zumiranjem i koračanjem po sličicama.
- Otvarajte `.png` ili `.bmx` datoteke i spremajte kao `.png`, višeslični `.c`, `.bmx` ili `.xbm` u `/ext/apps_data/iconedit/` (animacije izvoze numerirane `.png`/`.xbm` datoteke u podmapu).
- Pošaljite `.c` izlaz ikone izravno na računalo putem USB-a (ili primajte binarni `.png`/`.bmx` pomoću Python skripte iz repozitorija) bez vađenja SD kartice.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/rdefeo/iconedit)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Flipper Lab katalog](https://lab.flipper.net/apps/iconedit)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
