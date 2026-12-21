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

![Capture d'écran de NRF24 Tool sur Flipper Zero](/pack/screens/nrf24tool.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/OuinOuin74/nrf24tool" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un module nRF24L01+ au SPI du Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) et à `B2` (broche 6), puis ouvrez `Apps → GPIO → NRF24 → NRF24 Tool`.
- Utilisez `Emission` (TX) pour envoyer des paquets personnalisés en hex, ASCII ou par lots depuis un fichier texte avec journalisation, et `Reception` (RX) pour capturer des paquets (`OK` bascule l'affichage hex/ASCII).
- Utilisez `Sniffer` pour détecter passivement et sauvegarder des adresses de récepteurs Unifying, puis lancez `Bad Mouse` pour injecter des scripts clavier.
- Les listes d'adresses, réglages et journaux RX/TX sont enregistrés dans `/ext/apps_data/nrf24tool/` ; `Bad Mouse` utilise les scripts `.txt` et dispositions `.kl` de `/ext/badusb`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/OuinOuin74/nrf24tool)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Toutes les applications des packs](/fr/apps/pack/)
