---
title: "[SPI] Terminal"
description: "Application terminal pour l'interface SPI."
pack: extra
category: "GPIO"
appid: "flipper_spi_terminal"
lastUpdated: false
original: ["https://github.com/janwiesemann/flipper-spi-terminal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal"]
---
# [SPI] Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_spi_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Application terminal pour l'interface SPI.

![Capture d'écran de [SPI] Terminal sur Flipper Zero](/pack/screens/flipper_spi_terminal.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/flipper_spi_terminal.fap` |
| **Auteur** | Jan Wiesemann |
| **Version** | `0.4` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipper_spi_terminal) |

## Utilisation

- Connectez votre cible SPI aux broches GPIO du Flipper : `A7` (MOSI), `A6` (MISO), `B3` (SCK) et `A4` (CS).
- Ouvrez `Apps → GPIO → [SPI] Terminal` pour envoyer et inspecter le trafic SPI ; appuyez sur `OK` pour afficher l'aide à l'écran.
- Les derniers réglages du terminal sont sauvegardés automatiquement dans `/ext/apps_data/flipper_spi_terminal`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/janwiesemann/flipper-spi-terminal)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_spi_terminal)
- [← Toutes les applications des packs](/fr/apps/pack/)
