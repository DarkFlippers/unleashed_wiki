---
title: "LIDAR Emulator"
description: "Émet des motifs d'impulsions infrarouges émulant les signaux de LIDAR / jumelles laser via l'émetteur IR."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Émet des motifs d'impulsions infrarouges émulant les signaux de LIDAR / jumelles laser via l'émetteur IR.

![Capture d'écran de LIDAR Emulator sur Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Auteur** | regaly |
| **Version** | `0.3` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/lidar_emulator) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → LIDAR Emulator`, choisissez un motif dans `Predefined GUNs` ou ouvrez `Settings` pour sélectionner `IR Output` (LED IR interne ou GPIO externe `A7`, broche 2) et `5V on GPIO`.
- Visez votre cible de test et maintenez `OK` pour émettre en continu (la LED bleue s'allume pendant l'émission) ; appuyez sur `Back` pour quitter.
- Conçu pour tester la réactivité de brouilleurs LIDAR (ne peut pas brouiller les LIDAR de police ; l'impulsion minimale de l'IR interne est d'environ `2 µs` contre `10–30 ns` sur de vrais pistolets LIDAR).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/regaly/flipperzero-lidar_emulator)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/lidar_emulator)
- [← Toutes les applications des packs](/fr/apps/pack/)
