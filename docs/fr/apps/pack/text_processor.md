---
title: "Text processor"
description: "Créez, consultez et modifiez des fichiers jusqu'à 2 Go directement sur Flipper Zero en texte UTF-8 (latin et cyrillique) ou en HEX, avec clavier à l'écran intégré."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Outils / Editors</span>
</div>

Créez, consultez et modifiez des fichiers jusqu'à 2 Go directement sur Flipper Zero en texte UTF-8 (latin et cyrillique) ou en HEX, avec clavier à l'écran intégré.

![Capture d'écran de Text processor sur Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Outils |
| **Sous-dossier** | `Editors` |
| **Chemin SD** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Auteur** | @Fortunate |
| **Version** | `2.5` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Editors → Text processor` : sur l'écran d'accueil, `Left` affiche l'aide, `OK` ouvre la liste des fichiers et `Right` crée un nouveau fichier (le dernier dossier utilisé est mémorisé entre les lancements).
- Nouveau fichier : choisissez un dossier (`Up`/`Down` sélection, `Right` entrer, `Left` remonter), appuyez sur `OK`, saisissez le nom (`.txt` est prérempli après le curseur ; utilisez `DEL` pour changer l'extension) puis validez `OK` sur le clavier.
- Lecture et édition : `Up`/`Down` par ligne, `Left`/`Right` par page (maintenir pour accélérer), `OK` passe en édition/saisie, `Back` revient en arrière, appui long `OK` bascule Texte/HEX, appui long `Back` quitte en proposant d'enregistrer.
- Saisie : appui court `OK` minuscule, appui long `OK` majuscule ; `DEL` supprime après le curseur (maintenir pour supprimer avant) ; la touche en haut à droite alterne `ABC` (anglais), `123` (chiffres/symboles) et `АБВ` (russe). En HEX, `Up`/`Down` modifie le chiffre, `Left`/`Right` le sélectionne et `++` en fin de fichier ajoute un octet.
- Limites : lit les fichiers jusqu'à `2 Go` par blocs ; jusqu'à `8 Ko` de nouveau texte entre deux sauvegardes ; le cyrillique est pris en charge en UTF-8 dans le contenu (pas dans les noms de fichiers) ; changer la taille requiert au moins l'équivalent en espace libre sur la SD.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← Toutes les applications des packs](/fr/apps/pack/)
