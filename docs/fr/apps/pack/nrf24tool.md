---
title: "NRF24 Tool"
description: "Utilitaire pour NRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Utilitaire pour NRF24L01.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Auteur** | S. Terrier |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un module nRF24L01+ au SPI du Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) et à `B2` (broche 6).
- Ouvrez `Apps → GPIO → NRF24 → NRF24 Tool` et choisissez `Reception`, `Emission`, `Sniffer` ou `Bad Mouse`.
- Les listes d'adresses, paramètres et journaux RX/TX se trouvent dans `/ext/apps_data/nrf24tool/` ; `Bad Mouse` utilise les scripts `.txt` et dispositions `.kl` de `/ext/badusb`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/OuinOuin74/nrf24tool)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Toutes les applications des packs](/fr/apps/pack/)
