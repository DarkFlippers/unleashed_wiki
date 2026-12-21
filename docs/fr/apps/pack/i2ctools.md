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

![Capture d'écran de [GPIO] i2c Tools sur Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Auteur** | @NaejEL |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/i2ctools) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez votre cible I2C `3.3V` sur `C0` (`SCL`, broche 16), `C1` (`SDA`, broche 15) et `GND` ; utilisez un isolateur I2C comme `ISO1541` si la tension logique cible est incertaine.
- Ouvrez `Apps → GPIO → [GPIO] i2c Tools` pour lancer `Scanner` (trouver les adresses périphériques), `Sender` (envoyer des commandes et lire les réponses) ou écouter le trafic du bus.

## Notes du pack

C0 -> SCL / C1 -> SDA / GND -> GND.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/NaejEL/flipperzero-i2ctools)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Toutes les applications des packs](/fr/apps/pack/)
