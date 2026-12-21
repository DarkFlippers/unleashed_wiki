---
title: "USB Floppy"
description: "Émule un lecteur de disquettes USB (UFI) à partir d'une image disque 720 Ko ou 1,44 Mo."
pack: extra
category: "USB"
appid: "usb_floppy"
lastUpdated: false
original: ["https://github.com/piersroberts/flipperfloppy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy"]
---
# USB Floppy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_floppy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Émule un lecteur de disquettes USB (UFI) à partir d'une image disque 720 Ko ou 1,44 Mo.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | USB |
| **Chemin SD** | `/ext/apps/USB/usb_floppy.fap` |
| **Auteur** | piersroberts |
| **Version** | `0.1.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/piersroberts/flipperfloppy" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Placez des images disquette `.img` de taille exacte (`1,474,560` octets pour 1,44 Mo ou `737,280` octets pour 720 Ko) sur la carte SD.
- Ouvrez `Apps → USB → USB Floppy`, réglez `Transport` (`CBI` d'abord, ou `Bulk-Only` si le BIOS ne le voit pas) et `Write protect` (lecture seule), puis choisissez `Select disk image`.
- Pour démarrer un ancien PC, chargez d'abord l'image, branchez directement sur un port USB arrière (sans hub), activez le support USB legacy et démarrez sur `USB-FDD` ou `USB Floppy`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/piersroberts/flipperfloppy)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy)
- [← Toutes les applications des packs](/fr/apps/pack/)
