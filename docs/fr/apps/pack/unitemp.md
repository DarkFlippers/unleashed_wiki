---
title: "Temp sensors reader"
description: "Lecteur universel de capteurs de température."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lecteur universel de capteurs de température.

![Capture d'écran de Temp sensors reader sur Flipper Zero](/pack/screens/unitemp.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Auteur** | Quenon |
| **Version** | `2.2` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/unitemp) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez les capteurs sur `3V3` (`pin 9`) et `GND` (`8`/`11`/`18`) : Single/1-Wire `Data` sur GPIO (`pin 17` `1W` de préférence) ; SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` GPIO ; ou I2C.
- Ouvrez `Apps → GPIO → Sensors → Temp sensors reader`, choisissez `Add a new sensor`, configurez `Model`, `Name` ainsi que la broche ou `I2C address`, puis `Save`.
- Lisez en direct température, humidité, pression, CO2, indice de chaleur, point de rosée et indicateurs de qualité environnementale.
- Changez les unités (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) dans `Settings` ; les capteurs enregistrés sont stockés dans `/ext/unitemp/sensors.cfg`.

## Notes du pack

DHT11/22, DS18B20, BMP280, HTU21x et plus encore.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/quen0n/unitemp-flipperzero)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Toutes les applications des packs](/fr/apps/pack/)
