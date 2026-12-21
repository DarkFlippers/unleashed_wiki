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

![Capture d'écran de [INA2xx] INA Meter sur Flipper Zero](/pack/screens/ina_meter.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un capteur I2C TI `INA219`, `INA226` ou `INA228` sur `C0` (`SCL`, broche 16) et `C1` (`SDA`, broche 15) (consultez `Wiring info` dans l'application).
- Ouvrez `Apps → GPIO → Sensors → [INA2xx] INA Meter` ; appuyez sur `Left` pour la configuration (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` dans `/ext/apps_data/ina_meter/config.ini`) et `Back` pour la jauge.
- Maintenez `Down` sur l'écran jauge pour basculer rapidement entre deux valeurs de résistance shunt sans rouvrir les réglages.
- Choisissez les préréglages de précision `Low`/`Medium`/`High`/`Max` (`Averaging` `256`/`1024` sur INA226/INA228) et enregistrez des journaux CSV horodatés dans `/ext/apps_data/ina_meter/logs/`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/cepetr/flipper-tina)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Toutes les applications des packs](/fr/apps/pack/)
