---
title: "Channel Scanner"
description: "Balaye la bande 2,4 GHz pour visualiser l'occupation des canaux."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Balaye la bande 2,4 GHz pour visualiser l'occupation des canaux.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Auteur** | htotoo |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/nrf24channelscanner) |

## Utilisation

- Connectez un module nRF24L01+ au SPI du Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), à `B2` (broche 6) et au 5V (broche 1) si nécessaire.
- Ouvrez `Apps → GPIO → NRF24 → Channel Scanner` pour visualiser en direct l'occupation des canaux 2,4 GHz sur le spectre.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/htotoo/NRF24ChannelScanner)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Toutes les applications des packs](/fr/apps/pack/)
