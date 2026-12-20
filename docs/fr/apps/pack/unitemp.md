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

- Connectez un capteur numérique pris en charge (DHT11/22, DS18B20, BMP280, HTU21x, etc.) via I2C, SPI, 1-Wire ou une broche GPIO configurable.
- Ouvrez `Apps → GPIO → Sensors → Temp sensors reader`, choisissez `Add a new sensor`, définissez `Model`, `Name` ainsi que la broche ou `I2C address`, puis `Save`.
- Modifiez les unités de température et de pression dans `Settings` ; les définitions des capteurs sont enregistrées dans `/ext/unitemp/sensors.cfg`.

## Notes du pack

DHT11/22, DS18B20, BMP280, HTU21x et plus encore.

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/quen0n/unitemp-flipperzero)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Toutes les applications des packs](/fr/apps/pack/)
