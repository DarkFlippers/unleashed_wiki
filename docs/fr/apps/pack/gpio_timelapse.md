---
title: "[GPIO] Timelapse"
description: "Intervallomètre et déclencheur à distance pour appareils photo câblés au GPIO du Flipper Zero."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Intervallomètre et déclencheur à distance pour appareils photo câblés au GPIO du Flipper Zero.

![Capture d'écran de [GPIO] Timelapse sur Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Auteur** | Aurelius Rosenbaum |
| **Version** | `1.2` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## Utilisation

- Branchez un déclencheur photo 3 broches (via des optocoupleurs comme EL817C) sur le GPIO du Flipper, puis ouvrez `Apps → GPIO → [GPIO] Timelapse`.
- Réglez l'intervalle avec `Up`/`Down` et le nombre de vues avec `Left`/`Right` (`0` infini, `-1` `BULB` ; maintenez les flèches pour des pas de ±10).
- Appuyez sur `OK` pour démarrer/mettre en pause (délai de 3 secondes), maintenez `OK` pour le rétroéclairage, appuyez sur `Back` pour réinitialiser et maintenez `Back` pour quitter.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/gpio_timelapse)
- [← Toutes les applications des packs](/fr/apps/pack/)
