---
title: "NRF24 Scanner"
description: "Balaye les canaux nRF24L01+ à 2,4 GHz pour découvrir les appareils sans fil actifs et consigner leurs adresses."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Balaye les canaux nRF24L01+ à 2,4 GHz pour découvrir les appareils sans fil actifs et consigner leurs adresses.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Auteur** | vad7 |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un module radio nRF24L01+ au SPI du Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), à `B2` (broche 6) et au 5V (broche 1) si besoin.
- Ouvrez `Apps → GPIO → NRF24 → NRF24 Scanner` pour balayer les canaux 2,4 GHz à la recherche d'émetteurs nRF24 actifs.
- Les adresses détectées sont enregistrées sous forme de fichiers `.txt` dans `/ext/nrf24scan`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/vad7/nrf24scan)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Toutes les applications des packs](/fr/apps/pack/)
