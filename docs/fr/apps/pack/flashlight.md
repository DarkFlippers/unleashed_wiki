---
title: "Flashlight"
description: "Active le 3,3 V sur la broche 7/C3 lorsque vous appuyez sur OK et le laisse activé en quittant l'application."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Active le 3,3 V sur la broche 7/C3 lorsque vous appuyez sur OK et le laisse activé en quittant l'application.

![Capture d'écran de Flashlight sur Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/flashlight.fap` |
| **Auteur** | @xMasterX |
| **Version** | `1.3` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/flashlight) |

## Utilisation

- Branchez une LED externe entre la broche 7 (`C3`) du Flipper pour le `+` et une broche `GND`.
- Ouvrez `Apps → GPIO → Flashlight` et appuyez sur `OK` pour fournir du 3,3 V sur la broche 7 (`C3`) ; l'alimentation reste active après fermeture de l'application.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/xMasterX/flipper-flashlight)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flashlight)
- [← Toutes les applications des packs](/fr/apps/pack/)
