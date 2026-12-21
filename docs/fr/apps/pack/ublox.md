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

![Capture d'écran de u-blox GPS sur Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `GPS` |
| **Chemin SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Auteur** | liamur |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/ublox) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un GPS u-blox UBX v15+ (ex. SAM-M8Q, NEO-M9N, MAX-M10S) en I2C : `3V3` (Rouge), `GND` (Noir), `C1` `SDA` (Bleu) et `C0` `SCL` (Jaune).
- Ouvrez `Apps → GPIO → GPS → u-blox GPS` et sélectionnez `Data Display` pour la télémétrie en direct (affichage complet `Handheld` ou grande police `Car`, selon les unités métriques/impériales du Flipper).
- Appuyez sur `Right` sur l'écran de données pour activer/désactiver l'enregistrement de trace `.kml`, ou utilisez `Sync Time to GPS` depuis le menu pour régler l'horloge du Flipper.
- Ajustez `Refresh Rate`, `Display Mode`, `Platform Model` et `Odo Mode` dans l'application (consultez `Wiring` à tout moment pour le brochage).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/liamhays/ublox)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Toutes les applications des packs](/fr/apps/pack/)
