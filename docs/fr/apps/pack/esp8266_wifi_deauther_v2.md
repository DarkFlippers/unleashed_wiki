---
title: "Deauther v2"
description: "Fonctionne avec ESP8266 Deauther v2 par @SpacehuhnTech (GitHub)."
pack: extra
category: "GPIO"
appid: "esp8266_wifi_deauther_v2"
lastUpdated: false
original: ["https://github.com/Timmotools/flipperzero_esp8266_deautherv2", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther"]
---
# Deauther v2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_wifi_deauther_v2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Fonctionne avec ESP8266 Deauther v2 par @SpacehuhnTech (GitHub).

![Capture d'écran de Deauther v2 sur Flipper Zero](/pack/screens/esp8266_wifi_deauther_v2.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP8266` |
| **Chemin SD** | `/ext/apps/GPIO/ESP8266/esp8266_wifi_deauther_v2.fap` |
| **Auteur** | @Timmotools & @xMasterX |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Timmotools/flipperzero_esp8266_deautherv2" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un NodeMCU/ESP8266 flashé avec le firmware officiel SpacehuhnTech ESP8266 Deauther v2 : `G` → `GND`, `VIN` → `5V` (broche 1), `RX` → `U_TX` (broche 13), `TX` → `U_RX` (broche 14).
- Ouvrez `Apps → GPIO → ESP8266 → Deauther v2` pour scanner des cibles Wi-Fi et déclencher des commandes deauther directement depuis le Flipper.
- Aucun fork firmware ESP personnalisé n'est requis : les binaires standard SpacehuhnTech v2 fonctionnent directement.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Timmotools/flipperzero_esp8266_deautherv2)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther)
- [← Toutes les applications des packs](/fr/apps/pack/)
