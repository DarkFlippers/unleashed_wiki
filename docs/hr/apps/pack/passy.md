---
title: "Passport Reader"
description: "Čitanje elektroničkih putovnica i eMRTD putnih isprava putem NFC-a uz BAC autentifikaciju."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Čitanje elektroničkih putovnica i eMRTD putnih isprava putem NFC-a uz BAC autentifikaciju.

![Snimka zaslona aplikacije Passport Reader na Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/passy.fap` |
| **Autor** | bettse |
| **Verzija** | `1.6` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/passy) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → Passport Reader` i unesite MRZ BAC podatke putovnice: broj putovnice, datum rođenja i datum isteka.
- Položite stražnju stranu Flippera Zero ravno na NFC čip ePutovnice / eMRTD dokumenta za autentifikaciju i čitanje podataka.
- Uključite Flipper način `Debug` za otključavanje skrivenog izbornika `Advanced` radi pregleda dodatnih podatkovnih skupina (DG).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bettse/passy)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Flipper Lab katalog](https://lab.flipper.net/apps/passy)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
