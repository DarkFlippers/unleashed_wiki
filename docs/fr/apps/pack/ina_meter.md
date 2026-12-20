---
title: "[INA2xx] INA Meter"
description: "Application de lecture des capteurs TI INAxxx."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Application de lecture des capteurs TI INAxxx.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Auteur** | cepetr |
| **Version** | `0.8` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/ina_meter) |

## Utilisation

- Ouvrez `Apps → GPIO → Sensors → [INA2xx] INA Meter` et consultez `Wiring info` pour relier votre capteur TI INA2xx en I2C (`C0` SCL / `C1` SDA).
- Configurez `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision` et `Averaging` (enregistrés dans `/ext/apps_data/ina_meter/config.ini`).
- Suivez les mesures de tension, de courant et de puissance en direct à l'écran.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/cepetr/flipper-tina)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Toutes les applications des packs](/fr/apps/pack/)
