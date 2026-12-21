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

![Capture d'écran de [ESP8266] Deauther sur Flipper Zero](/pack/screens/esp8266_deauther.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez une carte DSTIKE Deauther ou un Wemos D1 Mini (flashé avec le `.bin` compagnon ESP8266) à l'UART du Flipper (`TX` 13 / `RX` 14) et au `5V` (broche 1).
- Ouvrez `Apps → GPIO → ESP8266 → [ESP8266] Deauther` pour scanner les réseaux Wi-Fi et lancer des actions deauth.
- Commandes : `Up`/`Down` parcourent les listes (maintenir pour défiler en continu), `OK` sélectionne, `Back` remonte d'un menu et un appui long sur `Back` quitte l'application.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/esp32)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← Toutes les applications des packs](/fr/apps/pack/)
