---
title: "[NRF24] Mouse Jacker"
description: "Fonctionne avec l'application NRF24 Sniffer pour réaliser des attaques MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Fonctionne avec l'application NRF24 Sniffer pour réaliser des attaques MouseJack.

![Capture d'écran de [NRF24] Mouse Jacker sur Flipper Zero](/pack/screens/nrf24_mouse_jacker.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Auteur** | @mothball187 & @xMasterX |
| **Version** | `1.2` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un module NRF24 en SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) plus `B2` (broche 6) et l'alimentation.
- Capturez d'abord les adresses cibles avec `[NRF24] Sniffer` dans `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Ouvrez `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, choisissez une adresse cible et sélectionnez un script `.txt` dans `/ext/badusb`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← Toutes les applications des packs](/fr/apps/pack/)
