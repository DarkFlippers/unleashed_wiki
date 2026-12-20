---
title: "u-blox GPS"
description: "Affiche et enregistre les données des modules GPS u-blox via I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Affiche et enregistre les données des modules GPS u-blox via I2C.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `GPS` |
| **Chemin SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Auteur** | liamur |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/ublox) |

## Utilisation

- Ouvrez `Apps → GPIO → GPS → u-blox GPS` et consultez `Wiring` pour relier un module GPS u-blox en I2C (`C0` SCL / `C1` SDA).
- Sélectionnez `Data Display` pour la télémétrie en direct, `Sync Time to GPS` pour régler l'horloge du Flipper, ou ajustez `Refresh Rate`, `Display Mode`, `Platform Model` et `Odo Mode`.
- Les traces GPS enregistrées sont sauvegardées au format `.kml`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/liamhays/ublox)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Toutes les applications des packs](/fr/apps/pack/)
