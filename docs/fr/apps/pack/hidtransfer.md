---
title: "HID File Transfer"
description: "Récupérez l'application cliente dans le dépôt d'origine."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Récupérez l'application cliente dans le dépôt d'origine.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | USB |
| **Chemin SD** | `/ext/apps/USB/hidtransfer.fap` |
| **Auteur** | Kavakuo |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Transfère des fichiers via USB HID (~260 Ko/s sur 6 points de terminaison) sans accès au stockage de masse USB ; requiert Windows (PowerShell, utilisateur standard suffisant) ou Linux (root requis).
- Étape 1 : ouvrez un éditeur de texte sur l'hôte, exécutez la charge BadUSB `HIDMinimalClient` (~3 min), enregistrez et exécutez le script PowerShell/Bash obtenu, puis extrayez et lancez le `.zip` créé.
- Étape 2 : ouvrez `Apps → USB → HID File Transfer`, choisissez `Send Client` pour transférer `HIDFullClient.zip`/`HIDFullClient.exe.zip` (~60 Ko/s), puis lancez `HIDFullClient` sur le PC.
- Utilisez `Send File` ou `Receive File` (ou `Debug Send`/`Debug Receive`) pour échanger des fichiers avec l'hôte.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Kavakuo/HID-File-Transfer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← Toutes les applications des packs](/fr/apps/pack/)
