---
title: "[GPIO] i2c Tools"
description: "Lien d'origine. Ensemble d'outils I2C pour Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Lien d'origine. Ensemble d'outils I2C pour Flipper Zero.

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Auteur** | @NaejEL |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/i2ctools) |

## Utilisation

- Reliez votre cible I2C 3,3 V à `C0` (`SCL`, broche 16), `C1` (`SDA`, broche 15) et `GND` ; utilisez un isolateur I2C si les niveaux de tension sont incertains.
- Ouvrez `Apps → GPIO → [GPIO] i2c Tools` pour scanner les adresses, écouter le trafic du bus ou inspecter les périphériques I2C connectés.

## Notes du pack

C0 -> SCL / C1 -> SDA / GND -> GND.

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/NaejEL/flipperzero-i2ctools)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Toutes les applications des packs](/fr/apps/pack/)
