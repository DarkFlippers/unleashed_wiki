---
title: "MIFARE Classic Editor"
description: "Application pour afficher et modifier les fichiers .nfc MIFARE Classic."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Application pour afficher et modifier les fichiers .nfc MIFARE Classic.

![Capture d'écran de MIFARE Classic Editor sur Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | NFC |
| **Sous-dossier** | `MIFARE` |
| **Chemin SD** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Auteur** | TollyH |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/mfc_editor) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → MIFARE → MIFARE Classic Editor` et chargez un dump `.nfc` MIFARE Classic Mini (0,3K), 1K ou 4K (UID de 4 ou 7 octets).
- Parcourez les données par secteur et bloc pour modifier des blocs bruts ou des champs dédiés (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`).
- Sur cartes UID 4 octets, utilisez le contrôle `BCC` intégré pour détecter et corriger un octet BCC invalide ; si un fichier shadow `.shd` existe, choisissez d'éditer le `.nfc` ou le `.shd`.
- Les valeurs entre crochets des bits d'accès indiquent les bits de contrôle attendus et se corrigent automatiquement ; des bits de contrôle invalides désactivent tout le secteur sur vraie carte, et une `Key B` lisible ne peut pas authentifier.

## Notes du pack

modifier des dumps directement sur le Flipper.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/mfc_editor)
- [← Toutes les applications des packs](/fr/apps/pack/)
