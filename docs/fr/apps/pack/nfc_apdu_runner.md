---
title: "NFC APDU Runner"
description: "Exécute des commandes APDU à partir de fichiers de script."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Exécute des commandes APDU à partir de fichiers de script.

![Capture d'écran de NFC APDU Runner sur Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Auteur** | SpenserCai |
| **Version** | `0.3` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Enregistrez des scripts `.apduscr` dans `/ext/apps_data/nfc_apdu_runner` avec `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (ou `iso14443_4b`) et `Data: ["<HEX>", ...]`.
- Ouvrez `Apps → NFC → NFC APDU Runner`, sélectionnez `Load Script` et maintenez la carte cible ISO14443-4A/4B contre le dos du Flipper pour exécuter les commandes.
- Consultez les réponses APDU en direct à l'écran et enregistrez les résultats dans des fichiers `.apdures` pour le décodage par modèles/TLV sur la plateforme web compagnon NARD.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/SpenserCai/nfc_apdu_runner)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← Toutes les applications des packs](/fr/apps/pack/)
