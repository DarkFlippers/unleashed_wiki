---
title: "MQ-3 Alcometer"
description: "Éthylotest basé sur un capteur MQ-3 avec étalonnage dynamique du zéro et échelle de taux d'alcoolémie."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Éthylotest basé sur un capteur MQ-3 avec étalonnage dynamique du zéro et échelle de taux d'alcoolémie.

![Capture d'écran de MQ-3 Alcometer sur Flipper Zero](/pack/screens/alcohol_sensor.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Auteur** | Serjantlk |
| **Version** | `1.0.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un module MQ-3 : `VCC` → broche 1 (`5V`), `GND` → broche 8 (`GND`), `HEATER` → `A7` (broche 2), `AOUT` → `C3` (broche 7, ADC ; utilisez un pont diviseur afin que `AOUT` ne dépasse jamais `2.048V`).
- Ouvrez `Apps → GPIO → Sensors → MQ-3 Alcometer`, appuyez sur `OK` pour le préchauffage de 30 s avec mise à zéro automatique, puis rappuyez sur `OK` et soufflez pendant la mesure de 10 s.
- Les résultats affichent la concentration maximale, une échelle d'intoxication à 5 niveaux (`Sober` à `Critical`) et le temps estimé avant retour à la sobriété ; le chauffage s'éteint automatiquement après 60 s d'inactivité.
- Commandes : `OK` lance un nouveau test, `Back` revient/quitte, `Left` ouvre le journal de mesures (`Up`/`Down` défilent, `OK` efface après confirmation).
- Les mesures sont ajoutées à `/ext/apps_data/alcohol_sensor/measuring.log` au format `DD.MM.YY HH:MM - X.XXX mg/l`.

## Notes du pack

Éthylotest fonctionnant avec un module externe capteur d'alcool MQ-3.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/serjantlk/MQ-3-Alcometer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Toutes les applications des packs](/fr/apps/pack/)
