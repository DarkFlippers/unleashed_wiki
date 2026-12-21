---
title: "[NRF24] Sniffer"
description: "Capture des adresses à utiliser avec l'application NRF24 Mouse Jacker pour réaliser des attaques MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Capture des adresses à utiliser avec l'application NRF24 Mouse Jacker pour réaliser des attaques MouseJack.

![Capture d'écran de [NRF24] Sniffer sur Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Auteur** | @mothball187 & @xMasterX |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un module NRF24 en SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) plus `B2` (broche 6) et l'alimentation.
- Ouvrez `Apps → GPIO → NRF24 → [NRF24] Sniffer` pour capturer les adresses des périphériques sans fil voisins destinées à `[NRF24] Mouse Jacker`.
- Consultez `/ext/nrfsniff` sur la carte SD pour retrouver les captures de l'application.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/nrf24)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← Toutes les applications des packs](/fr/apps/pack/)
