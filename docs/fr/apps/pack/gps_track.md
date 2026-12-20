---
title: "GPS Track"
description: "Traceur GPS NMEA avec navigation par fil d'Ariane."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Traceur GPS NMEA avec navigation par fil d'Ariane.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `GPS` |
| **Chemin SD** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Auteur** | xumbax |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un récepteur GPS NMEA externe à l'UART du Flipper (`TX` 13 / `RX` 14) et au 5V (broche 1).
- Ouvrez `Apps → GPIO → GPS → GPS Track` pour afficher les positions GPS en direct et suivre la trace fil d'Ariane ; les données sont enregistrées dans `/ext/apps_data`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/xumbax/GPS-Track)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Toutes les applications des packs](/fr/apps/pack/)
