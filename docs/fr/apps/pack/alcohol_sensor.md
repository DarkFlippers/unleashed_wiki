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

- Connectez un module capteur d'alcool MQ-3 externe au 5V (broche 1), GND et GPIO (`A7` broche 2 / `C3` broche 7) du Flipper.
- Ouvrez `Apps → GPIO → Sensors → MQ-3 Alcometer`, laissez l'étalonnage dynamique du zéro se stabiliser et testez les mesures d'haleine sur l'échelle.
- Les relevés sont enregistrés dans `/ext/apps_data/alcohol_sensor/measuring.log`.

## Notes du pack

Éthylotest fonctionnant avec un module externe capteur d'alcool MQ-3.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/serjantlk/MQ-3-Alcometer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Toutes les applications des packs](/fr/apps/pack/)
