---
title: "I2C BMS Reader"
description: "Lecteur de batteries SBS et outil de maintenance pour contrôleurs TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Lecteur de batteries SBS et outil de maintenance pour contrôleurs TI BQ30/BQ40.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Auteur** | gazirov |
| **Version** | `0.4.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez l'interface SMBus/I2C d'une batterie intelligente TI BQ30/BQ40 aux broches `C0` (broche 16, SCL), `C1` (broche 15, SDA) et GND du Flipper.
- Ouvrez `Apps → GPIO → I2C BMS Reader` pour lire les métriques de batterie SBS et effectuer des opérations de maintenance.

## Notes du pack

Lecteur et outil de maintenance de batteries SBS pour contrôleurs TI BQ30/BQ40 (via I2C).

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/gazirov/battery_reader)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Toutes les applications des packs](/fr/apps/pack/)
