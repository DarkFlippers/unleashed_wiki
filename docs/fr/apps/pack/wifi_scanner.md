---
title: "[WiFi] Scanner"
description: "Interface de module scanner Wi-Fi, basée sur ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Interface de module scanner Wi-Fi, basée sur ESP8266.

![Capture d'écran de [WiFi] Scanner sur Flipper Zero](/pack/screens/wifi_scanner.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Auteur** | @SequoiaSan & @xMasterX |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un ESP8266 (ex. Wemos D1 Mini, recommandé) ou un ESP32 flashé avec le firmware WiFi Scanner via UART (`TX` broche 13 / `RX` broche 14) et `5V` (`pin 1`).
- Ouvrez `Apps → GPIO → ESP32 → [WiFi] Scanner` et utilisez `Up`/`Down` dans la liste de scan pour parcourir les points d'accès voisins.
- Appuyez brièvement sur `OK` pour entrer en mode moniteur afin de localiser un AP précis, maintenez `OK` pour rescanner ou appuyez sur `Back` pour quitter.
- En mode moniteur, maintenez `OK` pour rescanner, appuyez brièvement sur `Back` pour revenir à la liste ou maintenez `Back` pour quitter.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/esp32)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Toutes les applications des packs](/fr/apps/pack/)
