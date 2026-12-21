---
title: "ATM player"
description: "Lecteur de musique ATM issu d'Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Médias / Players</span>
</div>

Lecteur de musique ATM issu d'Arduventure.

![Capture d'écran de ATM player sur Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Médias |
| **Sous-dossier** | `Players` |
| **Chemin SD** | `/ext/apps/Media/Players/atm.fap` |
| **Auteur** | @apfxtech |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Media → Players → ATM player` pour lire des morceaux chiptune ATMsynth à 4 canaux.
- Placez les fichiers texte DSL `.atm` dans `/ext/apps_assets/ATM/` ; le lecteur les compile en bytecode ATM au chargement.
- La syntaxe utilise `ATM1`, `NAME` optionnel, `ENTRY a b c d`, `TRACK ... ENDTRACK` et `END` (avec commentaires `#`, `NOTE 0..63`, `DELAY`, boucles, tempo/volume/vibrato et octets bruts `DB`).
- Utilisez le D-pad et `OK` pour contrôler la lecture, puis appuyez sur `Back` pour quitter.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/apfxtech/FlipperATM)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← Toutes les applications des packs](/fr/apps/pack/)
