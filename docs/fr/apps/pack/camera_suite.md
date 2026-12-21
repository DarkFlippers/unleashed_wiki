---
title: "[ESP32] Camera Suite"
description: "Application complète de caméra pour le module ESP32-CAM du Flipper Zero."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Application complète de caméra pour le module ESP32-CAM du Flipper Zero.

![Capture d'écran de [ESP32] Camera Suite sur Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Auteur** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Version** | `1.9` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/camera_suite) |

## Utilisation

- Connectez un module ESP32-CAM via UART (`TX 13` / `RX 14`), puis ouvrez `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Choisissez `Stream Camera to Screen` pour l'affichage en direct, ou ouvrez `Camera Settings` pour régler `Orientation`, `Dithering Type` et `Flash`.
- Configurez les retours dans `Application Settings` ou consultez `Camera Suite Guide` ; les photos `.bmp` capturées sont enregistrées dans `/ext/DCIM`.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/esp32)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/camera_suite)
- [← Toutes les applications des packs](/fr/apps/pack/)
