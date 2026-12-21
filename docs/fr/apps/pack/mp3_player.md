---
title: "MP3 Player"
description: "Lit n'importe quel MP3 sur le haut-parleur interne, un amplificateur I2S MAX98357A ou un PAM8403 filtré."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Médias / Players</span>
</div>

Lit n'importe quel MP3 sur le haut-parleur interne, un amplificateur I2S MAX98357A ou un PAM8403 filtré.

![Capture d'écran de MP3 Player sur Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Médias |
| **Sous-dossier** | `Players` |
| **Chemin SD** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Auteur** | Coolshrimp |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/mp3_player) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Placez vos fichiers MP3 dans `/ext/music` (ou choisissez un autre dossier via le sélecteur intégré) et ouvrez `Apps → Media → Players → MP3 Player`.
- Sélectionnez une seule sortie à la fois (`Internal`, `MAX98357A` ou `PAM8403`) avec volume, répétition et schéma de brochage intégré ; les réglages sont enregistrés dans `/ext/apps_data/mp3_player`.
- Câblez le matériel externe sur GPIO `A4`/`A6`/`A7`/`B3` et `5V` (broche 1) ; `PAM8403` sort un flux PDM à 500 kHz sur `pin 3`/`PA6` et nécessite un filtre passe-bas RC externe.
- La lecture sur le haut-parleur piézo interne est très faible et de basse fidélité en raison du matériel ; un ampli I2S externe `MAX98357A` est recommandé pour un son fort et clair.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/mp3_player)
- [← Toutes les applications des packs](/fr/apps/pack/)
