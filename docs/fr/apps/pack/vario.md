---
title: "[BME280] Vario"
description: "Variomètre pour le parapente et la randonnée utilisant le capteur de pression BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variomètre pour le parapente et la randonnée utilisant le capteur de pression BME280.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Auteur** | xumbax |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un capteur de pression BME280 en I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Ouvrez `Apps → GPIO → Sensors → [BME280] Vario` pour suivre le taux de montée/descente et l'altitude ; les journaux de session sont enregistrés dans `/ext/VarioLog.csv`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/xumbax/flipper-vario)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Toutes les applications des packs](/fr/apps/pack/)
