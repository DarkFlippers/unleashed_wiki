---
title: "Wii EC Analyser"
description: "Application pour tester les contrôleurs d'extension Wii."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Application pour tester les contrôleurs d'extension Wii.

![Capture d'écran de Wii EC Analyser sur Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Auteur** | @csBlueChip |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez une manette d'extension Wii (via WiiChuck/Nunchucky) sur l'I2C du Flipper : `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Avertissement : les adaptateurs WiiChuck/Nunchucky n'ont pas de détrompeur — vérifiez soigneusement le sens des broches avant branchement pour éviter une inversion de polarité.
- Ouvrez `Apps → GPIO → Testers → Wii EC Analyser` (l'écran d'accueil disparaît sur une touche ou après 3,5 s) pour tester et calibrer les Nunchuk et manettes classiques officiels.
- Seules les manettes acceptant l'initialisation sans chiffrement fonctionnent ; sur l'écran d'attente, appuyez sur `Left` pour l'écran d'accueil ou `Back` pour quitter.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← Toutes les applications des packs](/fr/apps/pack/)
