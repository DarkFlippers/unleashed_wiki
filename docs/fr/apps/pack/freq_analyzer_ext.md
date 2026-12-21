---
title: "Frequency Analyzer"
description: "Analyseur de fréquences Sub-GHz extrait du firmware Unleashed avec prise en charge des modules CC1101 externes."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Analyseur de fréquences Sub-GHz extrait du firmware Unleashed avec prise en charge des modules CC1101 externes.

![Capture d'écran de Frequency Analyzer sur Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Analyzers` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Auteur** | bolknote |
| **Version** | `1.3` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/hangman) |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Analyzers → Frequency Analyzer` et activez un émetteur Sub-GHz proche pour mesurer sa fréquence et son niveau de signal.
- En option, branchez un CC1101 externe via `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` et `5V GPIO (pin 1)` ; les listes personnalisées se chargent depuis `/ext/subghz/assets/setting_user`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Toutes les applications des packs](/fr/apps/pack/)
