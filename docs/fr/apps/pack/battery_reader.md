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

![Capture d'écran de I2C BMS Reader sur Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Auteur** | gazirov |
| **Version** | `0.4.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez l'interface SMBus/I2C d'une batterie intelligente (logique 3,3 V uniquement) aux broches Flipper `C0` (broche 16, `SCL`), `C1` (broche 15, `SDA`) et `GND` ; alimentez la batterie par son propre pack, jamais via le GPIO du Flipper.
- Ouvrez `Apps → GPIO → I2C BMS Reader` pour scanner le bus, lire les métriques SBS (tension, courant, charge, capacité, cycles, tensions par cellule) et exporter des rapports datés sur la carte SD.
- Détecte automatiquement les profils DJI `BQ40z307`/`BQ9003` et `BQ30z55`/`BQ30z554` avec préréglages DJI/TI `Unseal` et `Full Access`, `Clear PF` avec appui prolongé de confirmation et `Seal / Reset Access`.
- Sécurité : réparez les défauts physiques avant d'effacer le PF, rescellez toujours après intervention et évitez les packs endommagés ; les écritures BQ30 sont bloquées si une cellule est `< 3600 mV`, `> 4400 mV` ou si l'écart est `> 200 mV`.

## Notes du pack

Lecteur et outil de maintenance de batteries SBS pour contrôleurs TI BQ30/BQ40 (via I2C).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/gazirov/battery_reader)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Toutes les applications des packs](/fr/apps/pack/)
