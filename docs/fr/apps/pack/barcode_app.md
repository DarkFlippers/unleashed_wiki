---
title: "Barcode App"
description: "Permet d'afficher différents codes-barres sur l'écran du Flipper."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Outils</span>
</div>

Permet d'afficher différents codes-barres sur l'écran du Flipper.

![Capture d'écran de Barcode App sur Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Outils |
| **Chemin SD** | `/ext/apps/Tools/barcode_app.fap` |
| **Auteur** | @Kingal1337, AzureSky |
| **Version** | `2.1` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/barcode_app) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Barcode App` et choisissez `Create Barcode` (`Left`/`Right` sélectionnent le format), `Load Barcode` ou `Edit Barcode` (défilez tout en bas du formulaire d'édition pour supprimer).
- Prend en charge `UPC-A` (11/12 chiffres), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C` et `QR Code` Version 1 (jusqu'à 41 chiffres, 25 alphanumériques ou 17 caractères ASCII).
- Les claviers de saisie limitent les touches aux caractères valides du format ; UPC/EAN calculent automatiquement la clé de contrôle sur longueur courte, Code 128C complète les longueurs impaires et espaces/tirets sont ignorés.
- Les entrées `.txt` enregistrées se trouvent dans `/ext/apps_data/barcodes` ; consultez `Error Codes Info` en cas d'échec de validation.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/apps/barcode)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Kingal1337/flipper-barcode-generator)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/barcode_app)
- [← Toutes les applications des packs](/fr/apps/pack/)
