---
title: "QR Code"
description: "Génère et affiche des QR codes sur l'écran du Flipper Zero à partir de fichiers texte enregistrés sur la carte SD."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils</span>
</div>

Génère et affiche des QR codes sur l'écran du Flipper Zero à partir de fichiers texte enregistrés sur la carte SD.

![Capture d'écran de QR Code sur Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Chemin SD** | `/ext/apps/Tools/qrcode.fap` |
| **Auteur** | Bob Matcuk |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/qrcode) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Créez des fichiers texte `.qrcode` dans `/ext/qrcodes` avec `Filetype: QRCode`, `Version: 0` (plus rapide) et `Message: <text>`.
- Pour du texte multiligne ou un encodage manuel, utilisez `Version: 1` avec plusieurs lignes `Message:` et en option `QRMode` (`N` numérique, etc.), `QRVersion` et `QRECC` dans cet ordre (sélection automatique si omis).
- Ouvrez `Apps → Tools → QR Code` et choisissez un fichier `.qrcode` pour l'afficher à l'écran.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bmatcuk/flipperzero-qrcode)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/qrcode)
- [← Toutes les applications des packs](/fr/apps/pack/)
