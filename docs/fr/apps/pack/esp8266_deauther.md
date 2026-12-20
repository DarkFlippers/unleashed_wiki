---
title: "[ESP8266] Deauther"
description: "Interface pour le module DSTIKE Deauther, basé sur ESP8266."
pack: base
category: "GPIO"
appid: "esp8266_deauther"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth"]
---
# [ESP8266] Deauther

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_deauther.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Interface pour le module DSTIKE Deauther, basé sur ESP8266.

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP8266` |
| **Chemin SD** | `/ext/apps/GPIO/ESP8266/esp8266_deauther.fap` |
| **Auteur** | @SequoiaSan & @xMasterX |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez une carte DSTIKE ESP8266 Deauther à l'UART du Flipper (`TX 13` / `RX 14`) et au GPIO `5V` (broche 1).
- Ouvrez `Apps → GPIO → ESP8266 → [ESP8266] Deauther` pour contrôler le module connecté et lancer des scans réseau ou des commandes deauth.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/esp32)

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← Toutes les applications des packs](/fr/apps/pack/)
