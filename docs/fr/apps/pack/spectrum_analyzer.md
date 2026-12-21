---
title: "Spectrum Analyzer"
description: "Affiche un spectrogramme représentant visuellement les signaux RF autour de vous."
pack: base
category: "Sub-GHz"
appid: "spectrum_analyzer"
lastUpdated: false
original: ["https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer"]
---
# Spectrum Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spectrum_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Affiche un spectrogramme représentant visuellement les signaux RF autour de vous.

![Capture d'écran de Spectrum Analyzer sur Flipper Zero](/pack/screens/spectrum_analyzer.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Analyzers` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Analyzers/spectrum_analyzer.fap` |
| **Auteur** | @xMasterX & @theY4Kman & @ALEEF02 & @LittleHelper00 (original by @jolcese) |
| **Version** | `1.6` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/spectrum_analyzer) |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Analyzers → Spectrum Analyzer` pour tracer en direct l'amplitude des signaux Sub-GHz en fonction de la fréquence.
- Utilisez `Left`/`Right` pour changer de bande, `Up`/`Down` pour zoomer, `OK` pour ajuster la largeur de bande affichée, et maintenez `OK` pour basculer entre `DEFAULT` et `NARROW` (58 kHz).
- Lisez les rafales brèves grâce à l'indicateur persistant de pic `Last:` ; vos paramètres d'affichage sont sauvegardés automatiquement à la sortie.

## Notes du pack

Mode Ultra Narrow, balayage non consécutif des canaux et nombreuses améliorations par @ALEEF02 et @LittleHelper00.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/spectrum_analyzer)
- [← Toutes les applications des packs](/fr/apps/pack/)
