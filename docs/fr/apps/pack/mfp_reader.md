---
title: "MFP Reader"
description: "Lecteur, extracteur et émulateur MIFARE Plus SL3."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Lecteur, extracteur et émulateur MIFARE Plus SL3.

![Capture d'écran de MFP Reader sur Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Sous-dossier** | `MIFARE` |
| **Chemin SD** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Auteur** | Defensor7 |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/mfp_reader) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → MIFARE → MFP Reader`, sélectionnez `Read card` et plaquez une carte MIFARE Plus SL3 au dos du Flipper pour voir `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Appuyez sur `Right` (`Dump`) pour lancer une attaque par dictionnaire avec les clés intégrées et les fichiers `.dic` supplémentaires de la carte SD ; une grille en direct marque les secteurs dont `KeyA` et `KeyB` sont toutes deux récupérées.
- Inspectez les blocs dans `View dump`, enregistrez des dumps `.mfp` versionnés dans `/ext/apps_data/mfp_reader` ou ouvrez `Saved cards` pour `Emulate` ou `Delete`.
- Choisissez `Writable` (conserve les écritures du lecteur) ou `Read-only (discard)` pour une émulation SL3 complète ; les dumps d'émulation seule peuvent aussi être placés dans `/ext/mfp_emuonly`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/mfp_reader)
- [← Toutes les applications des packs](/fr/apps/pack/)
