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

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/noproto)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey)
- [← Toutes les applications des packs](/fr/apps/pack/)
