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

![Capture d'écran de ISO 15693-3 NFC Writer sur Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Auteur** | ch4istO |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → ISO 15693-3 NFC Writer` et plaquez un tag ISO 15693-3 / NFC-V (ex. `ICODE SLIX`) contre le dos du Flipper.
- Définissez `Set Address` et `Set Data` (4 octets par défaut) avant `Read/Write Single Block`, ou utilisez `Read Dump`, `Write Dump` et `FF to All Block` (dumps `.txt` dans `/ext/apps_data/ISO15693-3_Writer/`).
- Configurez les valeurs hex via `Set AFI` / `Set DSFID` pour écrire les identifiants système, ou utilisez `Lock Block`, `Lock All Blocks`, `Lock AFI` et `Lock DSFID` (tous les verrouillages sont permanents et irréversibles).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Toutes les applications des packs](/fr/apps/pack/)
