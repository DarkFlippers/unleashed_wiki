---
title: "RC2014 ColecoVision"
description: "Povezivanje s retro računalnim sustavom RC2014 ColecoVision putem GPIO konektora Flipper Zero."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Povezivanje s retro računalnim sustavom RC2014 ColecoVision putem GPIO konektora Flipper Zero.

![Snimka zaslona aplikacije RC2014 ColecoVision na Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/coleco.fap` |
| **Autor** | ezod |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Zahtijeva RC2014 opremljen video karticom `TMS9918A`, zvučnom karticom `SN76489`, RC2014 modulom za priključak kontrolera ColecoVision (8 podatkovnih linija + odabir načina) i Flipper GPIO multiplekserskom pločicom.
- Spojite GPIO multipleksersko sučelje na Flipper Zero GPIO konektor (koristi podesive GPIO pinove i `5V` na pinu 1); standardni stranicirani ROM moduli moraju se prilagoditi za adrese priključaka ColecoVision.
- Otvorite `Apps → GPIO → RC2014 ColecoVision` kako biste koristili Flipper Zero kao ColecoVision igraći kontroler za RC2014.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
