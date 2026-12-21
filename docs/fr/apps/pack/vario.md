---
title: "[BME280] Vario"
description: "Variomètre pour le parapente et la randonnée utilisant le capteur de pression BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variomètre pour le parapente et la randonnée utilisant le capteur de pression BME280.

![Capture d'écran de [BME280] Vario sur Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Auteur** | xumbax |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un BME280 ou BMP280 en I2C (détecte automatiquement `0x76`/`0x77`) : `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Ouvrez `Apps → GPIO → Sensors → [BME280] Vario` pour afficher l'altitude, la vitesse verticale filtrée par Kalman (barre `±5 m/s` et graphe ~228 s), la température et la pression.
- Sur l'écran principal, appuyez sur `Up` pour couper/activer l'audio (`M` = muet), `Down` pour le rétroéclairage permanent, `OK` pour le menu et `Back` pour quitter.
- Utilisez `Correct Alt.` dans le menu (`Up`/`Down` ±10 m, `OK` pour appliquer) ; `/ext/VarioLog.csv` enregistre toutes les 30 s et se réinitialise à chaque lancement.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/xumbax/flipper-vario)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Toutes les applications des packs](/fr/apps/pack/)
