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

![Capture d'écran de SD SPI sur Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Auteur** | Gl1tchub |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un adaptateur SD externe au SPI du Flipper : `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Ouvrez `Apps → GPIO → SD SPI` et lancez `SD Init` à chaque insertion de carte ; vérifiez que `R1` indique `NO ERROR` dans `SD Status` avant d'exécuter des commandes CMD42.
- Définissez `Password` et exécutez `SD Lock` ou `SD Unlock` ; `SD Force Erase` supprime un mot de passe inconnu mais efface définitivement toutes les données de la carte.
- Après le premier enregistrement, le mot de passe est stocké dans `/ext/apps_data/sdspi/pwd.txt`, modifiable sur ordinateur pour utiliser des caractères absents du clavier du Flipper.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Toutes les applications des packs](/fr/apps/pack/)
