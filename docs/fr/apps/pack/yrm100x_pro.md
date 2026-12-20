---
title: "YRM100X_PRO"
description: "Boîte à outils de lecture, écriture, clonage et gestion de tags RFID UHF."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Boîte à outils de lecture, écriture, clonage et gestion de tags RFID UHF.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UHF` |
| **Chemin SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Auteur** | @AlexeySmirnov74 |
| **Version** | `1.7` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/yrm100x_pro) |

## Utilisation

- Connectez un module RFID UHF YRM100X à l'UART du Flipper (`TX` 13 / `RX` 14) et au 5V (broche 1).
- Ouvrez `Apps → GPIO → UHF → YRM100X_PRO`, ajustez `Configure`, puis lancez `Read (Single)`, `Read (Multi)`, `Read Full` ou `Read Forever`.
- Utilisez `Get Info Bank on Tag`, `Check TAG Rewritable` et `Saved Dumps` pour écrire, cloner, verrouiller ou désactiver des tags ; les données sont enregistrées dans `/ext/apps_data/yrm100x_pro/`.

## Notes du pack

Boîte à outils RFID UHF de lecture, écriture, clonage, verrouillage et désactivation (kill) pour le module YRM100X.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Toutes les applications des packs](/fr/apps/pack/)
