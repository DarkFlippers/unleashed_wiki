---
title: "NFC Apdu Spy"
description: "Émule un badge ISO14443-4A et journalise tous les APDU envoyés par un téléphone."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Émule un badge ISO14443-4A et journalise tous les APDU envoyés par un téléphone.

![Capture d'écran de NFC Apdu Spy sur Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Auteur** | Menrix (Don_Key_Moustache) |
| **Version** | `1.0.2` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → NFC Apdu Spy`, choisissez un profil `.txt` dans `/ext/apps_data/nfc_apdu_spy/profiles` (ou faites `Scan` sur un vrai tag pour en créer un) et lancez l'espionnage.
- Approchez un téléphone ou un lecteur du Flipper pour émuler le tag ISO14443-4A / ISO-DEP et voir en direct les APDU bidirectionnels et réponses ; enregistrez les journaux `.txt` horodatés dans `/ext/apps_data/nfc_apdu_spy` à la sortie.
- Commandes : `Left`/`Right` ou appui long `OK` basculent la vue 1 bit/Niveaux de gris, `Back` arrête la capture (propose de sauvegarder) et appui long `OK` dans la liste des tags renomme ou supprime un profil.
- Éditez les profils `.txt` avec `# Name`, `UID`, `ATQA`, `SAK`, `ATS` et des règles `<APDU> <reply>` (utilisez `*` comme réponse par défaut générique).

## Notes du pack

Émule un tag ISO14443-4A / ISO-DEP avec profils modifiables et journalise tous les APDU et réponses en direct ainsi que dans `apps_data/nfc_apdu_spy`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Menrix/NFC_Apdu_Spy)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← Toutes les applications des packs](/fr/apps/pack/)
