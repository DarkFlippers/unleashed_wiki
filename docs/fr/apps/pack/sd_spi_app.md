---
title: "SD SPI"
description: "Gestion du verrouillage SPI des cartes SD."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Gestion du verrouillage SPI des cartes SD.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Auteur** | Gl1tchub |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un module lecteur de carte SD externe au SPI du Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Ouvrez `Apps → GPIO → SD SPI` et exécutez `SD Init` ou `SD Status` pour vérifier la carte connectée.
- Configurez `Password` et lancez `SD Lock`, `SD Unlock` ou `SD Force Erase` ; les données sont enregistrées dans `/ext/apps_data/sdspi`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Toutes les applications des packs](/fr/apps/pack/)
