---
title: "[HC-SR] Dist. Sensor"
description: "Lecteur de capteur de distance HC-SR(04)."
pack: base
category: "GPIO"
appid: "hc_sr04"
lastUpdated: false
original: ["https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04"]
---
# [HC-SR] Dist. Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hc_sr04.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lecteur de capteur de distance HC-SR(04).

![Capture d'écran de [HC-SR] Dist. Sensor sur Flipper Zero](/pack/screens/hc_sr04.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/hc_sr04.fap` |
| **Auteur** | @xMasterX (first implementation by @Sanqui) |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Branchez un capteur ultrasonique HC-SR04 sur `5V` (broche 1), `GND`, `TX` (broche 13) et `RX` (broche 14).
- Ouvrez `Apps → GPIO → Sensors → [HC-SR] Dist. Sensor` pour lire les mesures de distance en direct à l'écran.

## Notes du pack

(original par Sanqui) - Comment brancher -> (5V -> VCC) / (GND -> GND) / (13\.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04)
- [← Toutes les applications des packs](/fr/apps/pack/)
