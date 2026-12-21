---
title: "Flipper Share NFC"
description: "Transfert direct de fichiers entre Flipper via NFC."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Transfert direct de fichiers entre Flipper via NFC.

![Capture d'écran de Flipper Share NFC sur Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Auteur** | @lomalkin |
| **Version** | `1.5` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipper_share_nfc) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Sur le Flipper récepteur, ouvrez `Apps → NFC → Flipper Share NFC` et sélectionnez `Receive via NFC` ; sur l'émetteur, sélectionnez `Send via NFC`, choisissez un fichier et appuyez sur `OK`.
- Maintenez les antennes NFC des deux Flipper (bord supérieur/arrière) en contact ; fonctionne à ~7 Ko/s sur ISO14443-3A (le transport Flipper Share le plus rapide).
- Les transferts interrompus reprennent automatiquement dès que les antennes se touchent à nouveau ; les fichiers vérifiés par MD5 sont enregistrés dans `/ext/inbox/`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Toutes les applications des packs](/fr/apps/pack/)
