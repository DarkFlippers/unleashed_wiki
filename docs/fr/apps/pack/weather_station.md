---
title: "Weather Station"
description: "Reçoit les données météorologiques d'une large gamme de capteurs distants Sub-1 GHz pris en charge."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Reçoit les données météorologiques d'une large gamme de capteurs distants Sub-1 GHz pris en charge.

![Capture d'écran de Weather Station sur Flipper Zero](/pack/screens/weather_station.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Version** | `2.2` |
| **Catalogue officiel** | [Officiel (OFW)](https://lab.flipper.net/apps/weather_station) |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Sensors → Weather Station` et choisissez `Read Weather Station` pour recevoir les capteurs météo Sub-GHz voisins.
- Ajustez `Frequency`, `Hopping` et `Modulation` (CC1101 interne ou externe), ou utilisez `Lock Keyboard` lors d'une écoute prolongée.
- Choisissez `Read RAW File` pour décoder des paquets météo depuis une capture RAW `.sub` enregistrée dans `/ext/subghz`.

## Notes du pack

Prise en charge radio externe ajoutée + lecture de fichiers RAW (décodage des capteurs à partir d'un enregistrement Sub-GHz RAW sauvegardé) par @Lechnio.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/weather_station)
- [← Toutes les applications des packs](/fr/apps/pack/)
