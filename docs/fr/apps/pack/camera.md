---
title: "Camera"
description: "Flux vidéo en direct et capture photo ESP32-CAM."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Flux vidéo en direct et capture photo ESP32-CAM.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Auteur** | Z4urce |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/bt_trigger) |

## Utilisation

- Connectez un module ESP32-CAM à l'UART du Flipper (`TX` 13 / `RX` 14).
- Ouvrez `Apps → GPIO → ESP32 → Camera` pour afficher le flux en direct et prendre des photos.
- Les images `.bmp` capturées sont enregistrées dans `/ext/DCIM`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/Z4urce/flipper-camera)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Toutes les applications des packs](/fr/apps/pack/)
