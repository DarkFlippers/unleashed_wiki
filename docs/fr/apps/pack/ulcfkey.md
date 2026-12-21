---
title: "ULCFKey"
description: "Casse les cartes ULC contrefaites."
pack: extra
category: "NFC"
appid: "ulcfkey"
lastUpdated: false
original: ["https://github.com/noproto", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey"]
---
# ULCFKey

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ulcfkey.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Casse les cartes ULC contrefaites.

![Capture d'écran de ULCFKey sur Flipper Zero](/pack/screens/ulcfkey.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Sous-dossier** | `MIFARE` |
| **Chemin SD** | `/ext/apps/NFC/MIFARE/ulcfkey.fap` |
| **Auteur** | noproto |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → NFC → MIFARE → ULCFKey` et maintenez un tag MIFARE Ultralight C contrefait contre l'antenne NFC du Flipper Zero.
- Utilisez des dumps `.nfc` dans `/ext/nfc` ; les clés utilisateur et journaux sont écrits dans `/ext/nfc/assets/mf_ultralight_c_dict_user.nfc` et `/ext/nfc/.ulcfkey.log`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/noproto)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey)
- [← Toutes les applications des packs](/fr/apps/pack/)
