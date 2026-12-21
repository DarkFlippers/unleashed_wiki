---
title: "NFC Stock Manager"
description: "Upravljanje zalihama i inventarom putem NFC oznaka."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Upravljanje zalihama i inventarom putem NFC oznaka.

![Snimka zaslona aplikacije NFC Stock Manager na Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Autor** | Endika |
| **Verzija** | `0.1.7` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/nfc_stock_manager) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → NFC Stock Manager` i odaberite `Scan tag` za otvaranje postojeće stavke prema UID-u (uređivanje zalihe, minimalne zalihe i lokacije) ili stvaranje nove stavke.
- Pregledajte `Inventory` za ispis, `Edit` ili `Delete` stavki, ili koristite `Reset stock to 0` / `Clear all inventory` kada počinjete ispočetka.
- Pod `Settings → Select warehouse` pokrenite `New database`, `Switch existing` ili `Rename current` za `.bin` datoteke u `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Pokrenite `Settings → Export CSV` za izvoz aktivne baze skladišta u `.csv`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Endika/flipper-nfc-stock)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Flipper Lab katalog](https://lab.flipper.net/apps/nfc_stock_manager)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
