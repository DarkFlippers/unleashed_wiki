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

- Ouvrez `Apps → Tools → Clocks → DCF77 Transmitter`, choisissez un signal horaire (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` ou `HBG`) dans `Signal & LF` et appuyez sur `Start`.
- Utilisez `Advanced` pour configurer `Time warp` (pause, inversion ou accélération du temps), `Tx Ratio` ou une fréquence LF personnalisée (`20–200 kHz`).
- Activez les sorties `SubGHz` ou `Debug` (bande de base/RF GPIO configurable, LED, buzzer) ; les réglages sont sauvegardés dans `/ext/apps_data/dcf77`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/arha/flipper-dcf77)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Toutes les applications des packs](/fr/apps/pack/)
