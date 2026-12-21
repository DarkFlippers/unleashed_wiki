---
title: "USB CD-ROM"
description: "Émule un lecteur CD/DVD-ROM USB à partir d'images .iso stockées sur la carte SD."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Émule un lecteur CD/DVD-ROM USB à partir d'images .iso stockées sur la carte SD.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | USB |
| **Chemin SD** | `/ext/apps/USB/usb_cdrom.fap` |
| **Auteur** | piersroberts |
| **Version** | `0.1.2` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Placez des images `.iso` simples à secteurs de 2048 octets de moins de 4 Go sur la carte SD (`.bin`/`.cue`, `.nrg`, `.mdf` et CD audio non pris en charge).
- Ouvrez `Apps → USB → USB CD-ROM`, forcez en option `Disc type` (les images >912 Mo passent en DVD-ROM par défaut), choisissez `Insert disc` et connectez en USB.
- Appuyez sur `OK` pour éjecter (ou maintenez `OK` pour forcer l'éjection si `Locked` par le BIOS/DOS), rappuyez sur `OK` pour changer de fichier `.iso` à chaud et appuyez sur `Back` pour déconnecter.
- Pour démarrer un PC, sélectionnez d'abord le `.iso`, branchez directement sur un port USB arrière (sans hub) et choisissez `USB CDROM` ou `USB CD/DVD` dans le menu de démarrage.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/piersroberts/flippercd)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← Toutes les applications des packs](/fr/apps/pack/)
