---
title: "[NMEA] GPS"
description: "Fonctionne avec les modules GPS via UART à l'aide du protocole NMEA."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Fonctionne avec les modules GPS via UART à l'aide du protocole NMEA.

![Capture d'écran de [NMEA] GPS sur Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `GPS` |
| **Chemin SD** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Auteur** | @ezod & @xMasterX |
| **Version** | `1.5` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/gps_nmea) |

## Utilisation

- Branchez un module GPS NMEA 0183 sur `3.3V` (broche 9), `GND` (broche 11), `TX` (broche 13) et `RX` (broche 14), puis ouvrez `Apps → GPIO → GPS → [NMEA] GPS`.
- Maintenez `Up` pour faire défiler les débits en bauds (`4800`–`115200`, `9600` par défaut) et maintenez `Right` pour basculer la vitesse entre nœuds et km/h.
- Appuyez sur `OK` pour activer/désactiver le rétroéclairage permanent, et maintenez `Back` pour quitter.

## Notes du pack

fonctionne avec un module `NMEA 0183` via UART (broches 13TX, 14RX, GND sur le Flipper).

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/gps)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/ezod/flipperzero-gps)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/gps_nmea)
- [← Toutes les applications des packs](/fr/apps/pack/)
