---
title: "BadUSB MSC"
description: "Scripts BadUSB et stockage de masse USB isolé."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Scripts BadUSB et stockage de masse USB isolé.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | USB |
| **Chemin SD** | `/ext/apps/USB/badusb_msc.fap` |
| **Auteur** | ZombieDolphin |
| **Version** | `0.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Placez vos charges DuckyScript `.txt` dans `/ext/badusb` et ouvrez `Apps → USB → BadUSB MSC` pour exécuter un clavier HID conjointement avec un disque virtuel FAT16 persistant de 8 Mio (`drive.img`, nommé `BADUSBMSC` sous Windows).
- Utilisez `BadUSB` pour choisir un script et régler la disposition clavier (55 dispositions `.kl` auto-installées sans écraser les vôtres), l'identité USB ou le transport HID USB/BLE (le lecteur MSC fonctionne uniquement en USB).
- Utilisez `Files` pour parcourir et gérer les fichiers locaux du volume FAT16 isolé ; les données de l'application se trouvent dans `/ext/apps_data/badusb_msc`.
- Éjectez proprement `BADUSBMSC` sur l'hôte avant de fermer l'application ou de débrancher l'USB pour éviter toute corruption du disque virtuel.

## Notes du pack

Périphérique composite USB HID BadUSB + lecteur de stockage de masse USB FAT16 isolé avec gestionnaire de fichiers intégré. Correctifs RAM/OOM, stabilité USB HID/MSC, remontage FAT16, `assets/layouts` et nom de stockage configurable par @xMasterX.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Toutes les applications des packs](/fr/apps/pack/)
