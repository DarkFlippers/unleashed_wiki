---
title: "SubGHz Signal Generator"
description: "Générateur de signaux Sub-GHz pour Flipper Zero."
pack: extra
category: "Sub-GHz"
appid: "subghz_signal_gen"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator"]
---
# SubGHz Signal Generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_signal_gen.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Générateur de signaux Sub-GHz pour Flipper Zero.

![Capture d'écran de SubGHz Signal Generator sur Flipper Zero](/pack/screens/subghz_signal_gen.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/subghz_signal_gen.fap` |
| **Auteur** | @RocketGod-git |
| **Version** | `0.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Si vous utilisez un module CC1101 externe (prend en charge `5V` sur `pin 1`), branchez-le sur le connecteur GPIO avant de lancer l'application.
- Ouvrez `Apps → Sub-GHz → SubGHz Signal Generator` et choisissez une fréquence dans `300–348 MHz`, `387–464 MHz` ou `779–928 MHz`.
- Appuyez sur `Left`/`Right` pour vous déplacer entre les chiffres de fréquence et sur `Up`/`Down` pour ajuster le chiffre sélectionné (les valeurs hors bande sont corrigées automatiquement).
- Choisissez un mode de modulation/motif (comme une porteuse continue OOK 650 kHz) puis démarrez ou arrêtez la transmission à l'écran.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator)
- [← Toutes les applications des packs](/fr/apps/pack/)
