---
title: "ULCFKey (Next)"
description: "Casse les cartes ULC contrefaites."
pack: extra
category: "NFC"
appid: "ulcfkey_next"
lastUpdated: false
original: ["https://github.com/noproto", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey_next"]
---
# ULCFKey (Next)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ulcfkey_next.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Casse les cartes ULC contrefaites.

![Capture d'écran de ULCFKey (Next) sur Flipper Zero](/pack/screens/ulcfkey_next.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Sous-dossier** | `MIFARE` |
| **Chemin SD** | `/ext/apps/NFC/MIFARE/ulcfkey_next.fap` |
| **Auteur** | noproto |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → NFC → MIFARE → ULCFKey (Next)` et maintenez un tag MIFARE Ultralight C contrefait contre l'antenne NFC du Flipper Zero.
- Utilisez des fichiers `.nfc` dans `/ext/nfc` ; les clés récupérées et journaux sont écrits dans `/ext/nfc/assets/mf_ultralight_c_dict_user.nfc` et `/ext/nfc/.ulcfkey.log`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/noproto)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey_next)
- [← Toutes les applications des packs](/fr/apps/pack/)
