---
title: "[PMSx003] Airmon"
description: "Lecteur de capteurs Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lecteur de capteurs Plantower PMSx003.

![Capture d'écran de [PMSx003] Airmon sur Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Auteur** | 3cky |
| **Version** | `1.4` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/airmon) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un capteur Plantower `PMS5003`/`PMS7003`/`PMS9003` : broche 1 du Flipper (`5V`) → broche 1 du capteur (`5V`), broche 11 (`GND`) → broche 2 (`GND`), broche 13 (`TX`) → broche 4 (`RX`), broche 14 (`RX`) → broche 5 (`TX`).
- Ouvrez `Apps → GPIO → Sensors → [PMSx003] Airmon` pour activer l'alimentation GPIO 5 V et suivre en direct les concentrations PM1.0/PM2.5/PM10 et l'indice AQI calculé.
- Appuyez sur `Left`/`Right` pour basculer entre les modes d'affichage PM et AQI ; la LED du Flipper clignote à chaque mesure dans une couleur correspondant à l'AQI actuel.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/3cky/flipperzero-airmon)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Toutes les applications des packs](/fr/apps/pack/)
