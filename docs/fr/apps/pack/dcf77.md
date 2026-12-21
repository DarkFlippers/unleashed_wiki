---
title: "DCF77 Transmitter"
description: "Laboratoire d'émulation d'horloges radio avec DCF77, MSF, WWVB, JJY et autres, ainsi que de nombreuses fonctions de débogage."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils / Clocks</span>
</div>

Laboratoire d'émulation d'horloges radio avec DCF77, MSF, WWVB, JJY et autres, ainsi que de nombreuses fonctions de débogage.

![Capture d'écran de DCF77 Transmitter sur Flipper Zero](/pack/screens/dcf77.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Sous-dossier** | `Clocks` |
| **Chemin SD** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Auteur** | @arha |
| **Version** | `2.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/dcf77) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Clocks → DCF77 Transmitter`, choisissez un protocole (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` ou `HBG`) dans `Signal & LF`, puis sélectionnez `Start`.
- Utilisez `Advanced` pour `Time warp` (pause, marche arrière ou facteur minutes par seconde réelle), `Tx Ratio` (`x/y` trames pour simuler une mauvaise réception) ou une fréquence LF personnalisée (`20–200 kHz`).
- La portée LF interne à `77.5 kHz` est très faible ; essayez `125 kHz` (fréquence de résonance du Flipper) près de l'horloge, ou reliez un bâtonnet ferrite accordé / étage transistor à la sortie RF GPIO.
- Activez les sorties `SubGHz` (audible sur une radio portative) ou `Debug` (bande de base/RF GPIO configurable, LED, buzzer) ; les réglages sont sauvegardés dans `/ext/apps_data/dcf77`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/arha/flipper-dcf77)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Toutes les applications des packs](/fr/apps/pack/)
