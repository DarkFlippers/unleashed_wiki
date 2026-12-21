---
title: "WAV Player"
description: "Lecteur audio pour fichiers WAV ; il est recommandé de convertir les fichiers en PCM 8 bits non signé stéréo, mais d'autres formats peuvent aussi fonctionner."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Médias / Players</span>
</div>

Lecteur audio pour fichiers WAV ; il est recommandé de convertir les fichiers en PCM 8 bits non signé stéréo, mais d'autres formats peuvent aussi fonctionner.

![Capture d'écran de WAV Player sur Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Médias |
| **Sous-dossier** | `Players` |
| **Chemin SD** | `/ext/apps/Media/Players/wav_player.fap` |
| **Auteur** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Version** | `1.4` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/wav_player) |

## Utilisation

- Placez des fichiers `.wav` 8 bits ou 16 bits mono/stéréo dans `/ext/wav_player` sur votre carte microSD.
- Ouvrez `Apps → Media → Players → WAV Player` et choisissez un fichier `.wav` à lire sur le haut-parleur interne.
- En option, récupérez la sortie audio externe directement sur la broche GPIO `A6` (broche 3).

## Notes du pack

Corrigé et amélioré par LTVA1 -> Sort également l'audio sur la broche `PA6` `3(A6)`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/wav_player)
- [← Toutes les applications des packs](/fr/apps/pack/)
