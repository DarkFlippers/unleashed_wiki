---
title: "ISO 15693-3 NFC Writer"
description: "Lit et écrit des blocs de données sur des tags RFID/NFC haute fréquence ISO 15693-3 (NFC-V)."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lit et écrit des blocs de données sur des tags RFID/NFC haute fréquence ISO 15693-3 (NFC-V).

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Auteur** | ch4istO |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → NFC → ISO 15693-3 NFC Writer` et placez un tag ISO 15693-3 (NFC-V) au dos du Flipper.
- Utilisez `Read Single Block`, `Read Dump`, `Write Single Block`, `Write Dump` ou `FF to All Block` (fichiers `.txt` dans `/ext/apps_data/ISO15693-3_Writer`).
- Configurez `AFI`/`DSFID` ou verrouillez des blocs via `Lock Block`, `Lock All Blocks` et `Lock AFI` (le verrouillage est irréversible).

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Toutes les applications des packs](/fr/apps/pack/)
