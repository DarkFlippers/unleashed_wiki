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

![Capture d'écran de Channel Scanner sur Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Auteur** | htotoo |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/nrf24channelscanner) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un module nRF24L01+ : `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ non connecté ; ajoutez un condensateur 3,3–10 µF entre VCC et GND si instable).
- Ouvrez `Apps → GPIO → NRF24 → Channel Scanner`, appuyez brièvement sur `OK` pour démarrer/arrêter un balayage, ou maintenez `OK` pour un scan continu jusqu'à arrêt manuel.
- À l'arrêt, appuyez sur `Left`/`Right` pour inspecter les fréquences de canal (appui court ±1, appui long ±10) ; utilisez `Up`/`Down` pour ajuster le temps d'écoute par canal (recommandé : `150 us`).
- Maintenez `Back` pour quitter.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/htotoo/NRF24ChannelScanner)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Toutes les applications des packs](/fr/apps/pack/)
