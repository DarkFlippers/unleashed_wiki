---
title: "HID iClass (PicoPass)"
description: "Application pour communiquer avec les tags PicoPass (iClass)."
pack: base
category: "NFC"
appid: "picopass"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/picopass"]
---
# HID iClass (PicoPass)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/picopass.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Application pour communiquer avec les tags PicoPass (iClass).

![Capture d'écran de HID iClass (PicoPass) sur Flipper Zero](/pack/screens/picopass.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | NFC |
| **Sous-dossier** | `Access` |
| **Chemin SD** | `/ext/apps/NFC/Access/picopass.fap` |
| **Version** | `1.23` |
| **Catalogue officiel** | [Officiel (OFW)](https://lab.flipper.net/apps/picopass) |

## Utilisation

- Ouvrez `Apps → NFC → Access → HID iClass (PicoPass)` et placez un badge PicoPass/iClass au dos du Flipper pour le lire ou l'inspecter.
- Ajoutez des clés elite personnalisées dans `/ext/apps_data/picopass/assets/iclass_elite_dict_user.txt` pour l'authentification par dictionnaire.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/picopass)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/picopass)
- [← Toutes les applications des packs](/fr/apps/pack/)
