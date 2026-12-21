---
title: "NFC Magic"
description: "Application pour écrire sur des tags NFC dont le secteur 0 est modifiable."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Application pour écrire sur des tags NFC dont le secteur 0 est modifiable.

![Capture d'écran de NFC Magic sur Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | NFC |
| **Sous-dossier** | `MIFARE` |
| **Chemin SD** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Version** | `2.4` |
| **Catalogue officiel** | [Officiel (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## Utilisation

- Ouvrez `Apps → NFC → MIFARE → NFC Magic` et placez un badge magic (secteur 0 inscriptible) contre le Flipper pour l'identifier.
- Utilisez `Write` (avec un fichier `.nfc`), `Write UID`, `Dump` ou `Wipe` pour programmer ou effacer le badge.
- Exécutez selon les besoins les options propres à la puce comme `Auth With Password`, `Change password`, `Set Shadow Mode` et les bascules du mode Direct Write.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/nfc_magic)
- [← Toutes les applications des packs](/fr/apps/pack/)
