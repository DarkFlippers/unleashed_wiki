---
title: "Radiation Sensor"
description: "Fonctionne avec le module externe RadSens."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Fonctionne avec le module externe RadSens.

![Capture d'écran de Radiation Sensor sur Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Auteur** | @sionyx |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/radsens) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un module dosimètre à tube Geiger RadSens sur les broches I2C du Flipper (`C0` SCL / `C1` SDA) et ouvrez `Apps → GPIO → Sensors → Radiation Sensor`.
- Appuyez sur `Up` pour activer/désactiver une impulsion vibrante à chaque particule détectée, `Right` pour passer en mode graphique et `Left` pour revenir en mode mesure.
- RadSens continue de compter les particules tant qu'il est alimenté, et l'application conserve les comptages cumulés d'un lancement à l'autre.

## Notes du pack

fonctionne avec le module RadSens.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/sionyx/flipper_radsens)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/radsens)
- [← Toutes les applications des packs](/fr/apps/pack/)
