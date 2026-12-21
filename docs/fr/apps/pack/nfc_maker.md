---
title: "NFC Maker"
description: "Crée des fichiers NFC pour adresses MAC Bluetooth, contacts, liens, e-mails, numéros de téléphone, textes et réseaux Wi-Fi."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Crée des fichiers NFC pour adresses MAC Bluetooth, contacts, liens, e-mails, numéros de téléphone, textes et réseaux Wi-Fi.

![Capture d'écran de NFC Maker sur Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_maker.fap` |
| **Auteur** | @WillyJL |
| **Version** | `2.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → NFC Maker` et choisissez un modèle NDEF (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note` ou `Empty`).
- Sélectionnez un type de tag cible : `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K` ou `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Remplissez les champs (`Open`, `WPA 2 Personal` ou `WPA 2 Enterprise` pour le Wi-Fi) et enregistrez le fichier `.nfc` généré dans `/ext/nfc`.
- Émulez ou écrivez le fichier enregistré depuis `NFC → Saved` ; notez qu'iOS/les iPhone ne prennent pas en charge certains types NDEF comme `Contact Vcard` et `WiFi Login`.

## Notes du pack

créer des tags avec URL, Wi-Fi et autres données.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← Toutes les applications des packs](/fr/apps/pack/)
