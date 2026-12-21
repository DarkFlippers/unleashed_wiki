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

![Capture d'écran de GPS Track sur Flipper Zero](/pack/screens/gps_track.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un module GPS NMEA 0183 au GPIO du Flipper : `VCC` → broche `9` (`3.3V`), `GND` → broche `11`, GPS `TX` → broche `14` (`RX`) et GPS `RX` optionnel → broche `13` (`TX`).
- Ouvrez `Apps → GPIO → GPS → GPS Track` pour voir coordonnées, vitesse, cap, altitude, satellites et heure locale ; la LED clignote en rouge (aucun signal), bleu (signal sans fix) ou vert (fix).
- Utilisez `Breadcrumbs (CRUMBS)` pour journaliser automatiquement des points (1 min après fix, puis toutes les 10 min / ≥50 m) et revenir sur vos pas par flèche + LED (vert <15°, jaune/cyan 15–45°, magenta/bleu 45–90°, rouge >90°).
- Prend en charge la mesure de surface (jusqu'à 30 sommets adaptatifs en v2.0) ou les diagnostics de dump NMEA (v1.0) ; les données sont enregistrées dans `/ext/apps_data`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/xumbax/GPS-Track)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Toutes les applications des packs](/fr/apps/pack/)
