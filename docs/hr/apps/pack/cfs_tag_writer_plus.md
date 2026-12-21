---
title: "CFS Tag Writer+"
description: "Čitanje, pisanje i kloniranje NFC oznaka za kaleme CFS filamenta."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Čitanje, pisanje i kloniranje NFC oznaka za kaleme CFS filamenta.

![Snimka zaslona aplikacije CFS Tag Writer+ na Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Autor** | BaniMun |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → CFS Tag Writer+` i prislonite Creality CFS oznaku špule — ili bilo koju upisivu generičku `MIFARE Classic 1K` oznaku — na stražnju stranu Flippera.
- Koristite `Reading tags` za pregled marke, materijala, boje, težine, duljine, serijskog broja, UID-a i 48-bajtnog ASCII+hex sadržaja pod `Raw / Details`.
- Koristite `Writing tags` (`brand → material → color → weight`, s 240 imenovanih nijansi boja), `Clone & Edit`, `Dual tag (x2)` (uz upit za zamjenu obje oznake špule) ili `Erasing`.
- Upravljajte spremljenim standardnim `.nfc` oznakama i predlošcima pod `Saved Tags` i `Template` u `/ext/apps_data/cfs_tag_writer_plus`.

## Napomene paketa

Čitanje, pisanje, kloniranje i brisanje NFC oznaka za kaleme CFS filamenta — odabir marke/materijala/boje/težine, biblioteka spremljenih oznaka i višekratni predlošci kalema.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/BaniMun/cfs-tag-writer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Flipper Lab katalog](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
