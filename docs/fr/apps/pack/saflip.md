---
title: "SaFlip"
description: "Outil hôtelier SaFlip pour Flipper Zero."
pack: extra
category: "NFC"
appid: "saflip"
lastUpdated: false
original: ["https://github.com/aaronjamt/saflip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip"]
---
# SaFlip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/saflip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Outil hôtelier SaFlip pour Flipper Zero.

![Capture d'écran de SaFlip sur Flipper Zero](/pack/screens/saflip.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Sous-dossier** | `Access` |
| **Chemin SD** | `/ext/apps/NFC/Access/saflip.fap` |
| **Auteur** | Aaronjamt |
| **Version** | `0.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/aaronjamt/saflip" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Access → SaFlip` pour travailler avec des badges et serrures Saflok MIFARE Classic (MFC) (`Read Card`, `Create` ou fichiers `.nfc` sous `Saved`).
- Inspectez ou modifiez les données Basic Access, clés variables, UID (`Edit`, `Change UID`, `Info`) ou lisez en temps réel les journaux de serrure/carte.
- Utilisez `Emulate`, `Write`, `Save` ou `Save as NFC` (vers `/ext/nfc`) ; notez que `Write` formate automatiquement selon la carte présentée (en ignorant le type choisi dans `Edit`/`Create`) et que `Optional Function` des clés variables n'est pas testée.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/aaronjamt/saflip)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip)
- [← Toutes les applications des packs](/fr/apps/pack/)
