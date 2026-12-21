---
title: "ESP Flasher"
description: "Mode QuickFlash et autres améliorations par @WillyJL, sources des firmwares Marauder et BlackMagic."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Mode QuickFlash et autres améliorations par @WillyJL, sources des firmwares Marauder et BlackMagic.

![Capture d'écran de ESP Flasher sur Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Auteur** | 0xchocolate |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/esp_flasher) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez une cible ESP (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2` ou Wi-Fi Devboard) à l'UART du Flipper (`TX` 13 / `RX` 14), au `5V` (broche 1) et aux broches boot/reset en option.
- Ouvrez `Apps → GPIO → ESP32 → ESP Flasher` pour flasher un firmware directement depuis la carte SD sans PC en mode standard ou `QuickFlash`.
- Pour Marauder sur la Wi-Fi Devboard, copiez les 3 binaires (`0x1000` bootloader, `0x8000` partitions, `0x10000` firmware ; `Boot App` n'est pas nécessaire, alors que d'autres cartes ESP utilisent généralement les 4 fichiers).
- Utilisez avec prudence : les adresses de décalage en mémoire flash sont codées en dur par famille de puce ESP.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/esp_flasher)
- [← Toutes les applications des packs](/fr/apps/pack/)
