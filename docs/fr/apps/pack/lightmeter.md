---
title: "Lightmeter"
description: "Posemètre pour la photographie."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Posemètre pour la photographie.

![Capture d'écran de Lightmeter sur Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Auteur** | Oleksii Kutuzov |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/lightmeter) |

## Utilisation

- Branchez un capteur de lumière I2C BH1750 ou MAX44009 sur `3.3V`, `GND`, `C0` (`SCL`) et `C1` (`SDA`) (vérifiez dans `Help and Pinout`).
- Ouvrez `Apps → GPIO → Sensors → Lightmeter` et sélectionnez `Sensor`, `I2C address` et `Resolution`.
- Ajustez `ISO`, `ND factor` et `Diffusion dome` pour les mesures d'exposition, ou activez `Lux meter only` pour la lecture brute en lux.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/lightmeter)
- [← Toutes les applications des packs](/fr/apps/pack/)
