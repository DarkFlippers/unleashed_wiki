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

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_login.fap` |
| **Auteur** | Play2BReal |
| **Version** | `1.1.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez le Flipper Zero à votre ordinateur en USB HID ou BLE HID, puis ouvrez `Apps → NFC → NFC Login`.
- Utilisez `Add NFC Card` pour enregistrer un badge, consultez les entrées dans `List Cards` et choisissez `Start Scan` pour vous authentifier au passage d'un badge enregistré.
- Configurez le comportement dans `Settings` ; les dispositions clavier `.kl` sont chargées depuis `/ext/badusb/assets/layouts` et les données se trouvent dans `/ext/apps_data/nfc_login`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/Play2BReal/NFC-Login)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Toutes les applications des packs](/fr/apps/pack/)
