---
title: "FlipNote"
description: "Un véritable éditeur de texte pour Flipper Zero. Ouvrez, modifiez et enregistrez des fichiers directement sur l'appareil."
pack: base
category: "Tools"
appid: "flipnote"
lastUpdated: false
original: ["https://github.com/morty517/flipnote", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote"]
---
# FlipNote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipnote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Outils / Editors</span>
</div>

Un véritable éditeur de texte pour Flipper Zero. Ouvrez, modifiez et enregistrez des fichiers directement sur l'appareil.

![Capture d'écran de FlipNote sur Flipper Zero](/pack/screens/flipnote.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Outils |
| **Sous-dossier** | `Editors` |
| **Chemin SD** | `/ext/apps/Tools/Editors/flipnote.fap` |
| **Auteur** | morty517 |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipnote) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/morty517/flipnote" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Editors → FlipNote` ; lit en continu de gros fichiers SD via un tampon virtuel d'environ 80 lignes avec numéros de ligne activables et 8 niveaux de zoom (`0.25×`–`2.00×`).
- Éditeur : `Up`/`Down` changent de ligne, `Left`/`Right` défilent horizontalement, appui court `OK` ajoute une ligne vide, appui long `OK` édite (symboles `: " / \ | ? *`), appui court `Back` ouvre le menu, appui long `Back` quitte.
- Menu : `Left`/`Right` changent d'onglet `F` (Fichier), `E` (Édition) et `V` (Vue), `Up`/`Down` sélectionnent, `OK` exécute et `Back` ferme.
- Utilisez `Save As` avec un chemin complet (ex. `/ext/notes/todo.txt`) ou un nom de fichier, et `E` pour `Find` (`Up`/`Down` sautent aux occurrences, `Back` quitte), `Find+Replace`, `Copy Line`, `Paste Line`, `Delete row` et `Goto Row`.

## Notes du pack

+ clavier personnalisé ajouté avec symboles supplémentaires.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/morty517/flipnote)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipnote)
- [← Toutes les applications des packs](/fr/apps/pack/)
