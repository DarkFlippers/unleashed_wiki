---
title: "NFC Login"
description: "Connexion sur ordinateur par NFC via USB HID ou BLE HID."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Connexion sur ordinateur par NFC via USB HID ou BLE HID.

![Capture d'écran de NFC Login sur Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_login.fap` |
| **Auteur** | Play2BReal |
| **Version** | `1.1.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez le Flipper à votre ordinateur en USB HID ou BLE HID et ouvrez `Apps → NFC → NFC Login` (le premier lancement propose un code AES-256-CBC optionnel lié à l'enclave sécurisée du Flipper).
- Choisissez `Add NFC Card` (ou importez un `.nfc`), nommez-la, présentez le tag et attribuez un mot de passe ; gérez les entrées dans `List Cards` (stockées dans `/ext/apps_data/nfc_login`).
- Sélectionnez `Start Scan` et présentez un tag enregistré pour saisir automatiquement son mot de passe ; appuyez sur `Back` pour arrêter le scan.
- Dans `Settings`, basculez entre USB/BLE, réglez les délais, le comportement d'Entrée, les dispositions `.kl` (`/ext/badusb/assets/layouts`) ou `Active Scan` (`ON` maintient le champ actif ; `OFF` demande d'appuyer sur `OK` à chaque scan).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Play2BReal/NFC-Login)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Toutes les applications des packs](/fr/apps/pack/)
