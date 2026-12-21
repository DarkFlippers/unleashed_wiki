---
title: "Sniffer MS"
description: "Intercepte les paquets de claviers et souris sans fil sur 2,4 GHz avec un module radio externe nRF24L01+."
pack: extra
category: "GPIO"
appid: "nrf24_sniffer_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms"]
---
# Sniffer MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Intercepte les paquets de claviers et souris sans fil sur 2,4 GHz avec un module radio externe nRF24L01+.

![Capture d'écran de Sniffer MS sur Flipper Zero](/pack/screens/nrf24_sniffer_ms.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer_ms.fap` |
| **Auteur** | bolknote |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/hangman) |

## Utilisation

- Connectez un module nRF24L01+ au SPI du Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) et à `B2` (broche 6).
- Ouvrez `Apps → GPIO → NRF24 → Sniffer MS` pour capturer les paquets de claviers et souris sans fil 2,4 GHz.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Toutes les applications des packs](/fr/apps/pack/)
