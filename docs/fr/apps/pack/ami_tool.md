---
title: "AmiTool"
description: "Boîte à outils NTAG215 pour Flipper Zero dédiée aux tags utilisés avec les consoles de jeu."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

Boîte à outils NTAG215 pour Flipper Zero dédiée aux tags utilisés avec les consoles de jeu.

![Capture d'écran de AmiTool sur Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Sous-dossier** | `Gaming` |
| **Chemin SD** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Auteur** | Firefox2100 |
| **Version** | `0.3.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Gaming → AmiTool` et choisissez `Read`, `Generate` (`Select by Name` ou `Select by Games`) ou `Blank Tag Emulation`.
- Placez votre propre `key_retail.bin` dans `/ext/apps_data/ami_tool` pour activer la génération de personnages et la randomisation `Change UID` (non fourni).
- Depuis un tag chargé, choisissez `Emulate`, `Write to Tag` (`NTAG215` vierge), `Change UID`, `Usage Info` ou `Save to Storage` en `.nfc` ; les tags générés démarrent vierges sans données de propriétaire ni de jeu.
- Maintenez le dos du Flipper contre le lecteur de la console ou le tag physique pendant l'émulation ou l'écriture, et sauvegardez d'abord les tags importants.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Firefox2100/ami-tool)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← Toutes les applications des packs](/fr/apps/pack/)
