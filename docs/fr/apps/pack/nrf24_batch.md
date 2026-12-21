---
title: "NRF24 Batch"
description: "Exécute par lots des commandes de balayage, capture et injection nRF24L01+ depuis des scripts stockés sur la carte SD."
pack: extra
category: "GPIO"
appid: "nrf24_batch"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch"]
---
# NRF24 Batch

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_batch.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Exécute par lots des commandes de balayage, capture et injection nRF24L01+ depuis des scripts stockés sur la carte SD.

![Capture d'écran de NRF24 Batch sur Flipper Zero](/pack/screens/nrf24_batch.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24_batch.fap` |
| **Auteur** | bolknote |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/hangman) |

## Utilisation

- Connectez un module nRF24L01+ au SPI du Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), à `B2` (broche 6) et au 5V (broche 1) si nécessaire.
- Placez vos scripts de commandes par lot `.txt` dans `/ext/nrf24batch`.
- Ouvrez `Apps → GPIO → NRF24 → NRF24 Batch` et sélectionnez un script pour exécuter automatiquement des étapes de scan, d'écoute ou d'injection.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Toutes les applications des packs](/fr/apps/pack/)
