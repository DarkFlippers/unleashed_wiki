---
title: "NFC Stock Manager"
description: "Gestisce gli articoli di inventario tramite tag NFC."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Gestisce gli articoli di inventario tramite tag NFC.

![Screenshot di NFC Stock Manager su Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Autore** | Endika |
| **Versione** | `0.1.7` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/nfc_stock_manager) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → NFC Stock Manager` e seleziona `Scan tag` per aprire un articolo esistente tramite UID (modificando giacenza, scorta minima e posizione) o crearne uno nuovo.
- Sfoglia `Inventory` per elencare, fare `Edit` o `Delete` degli articoli, oppure usa `Reset stock to 0` / `Clear all inventory` per ripartire da zero.
- In `Settings → Select warehouse` esegui `New database`, `Switch existing` o `Rename current` per i file `.bin` in `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Esegui `Settings → Export CSV` per esportare il database di magazzino attivo in `.csv`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Endika/flipper-nfc-stock)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/nfc_stock_manager)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
