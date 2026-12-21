---
title: "NFC Stock Manager"
description: "Gérez un inventaire d'articles à l'aide de tags NFC."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Gérez un inventaire d'articles à l'aide de tags NFC.

![Capture d'écran de NFC Stock Manager sur Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Auteur** | Endika |
| **Version** | `0.1.7` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/nfc_stock_manager) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → NFC Stock Manager` et sélectionnez `Scan tag` pour ouvrir un article existant par UID (modification du stock, stock minimum et emplacement) ou créer un nouvel article.
- Parcourez `Inventory` pour lister, `Edit` ou `Delete` des articles, ou utilisez `Reset stock to 0` / `Clear all inventory` pour repartir à zéro.
- Dans `Settings → Select warehouse`, lancez `New database`, `Switch existing` ou `Rename current` pour les fichiers `.bin` dans `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Lancez `Settings → Export CSV` pour exporter la base de l'entrepôt actif en `.csv`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Endika/flipper-nfc-stock)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/nfc_stock_manager)
- [← Toutes les applications des packs](/fr/apps/pack/)
