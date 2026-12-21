---
title: "TagTinker"
description: "Outil pédagogique d'étude d'étiquettes électroniques de gondole (ESL) pour matériel personnel."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Outil pédagogique d'étude d'étiquettes électroniques de gondole (ESL) pour matériel personnel.

![Capture d'écran de TagTinker sur Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/tagtinker.fap` |
| **Auteur** | i12bp8 |
| **Version** | `2.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → TagTinker` pour envoyer des commandes IR (`Change Page`, `Diagnostic Page`) ou des images `.bmp` tramées (via le préparateur d'images web) vers des étiquettes électroniques IR vous appartenant.
- Réglez `Page`, `Duration`/`Forever` et `Repeats`, puis choisissez `>> Transmit <<` ; configurez `Width`, `Height` et `Color` (`>> Save <<`, stocké dans `/ext/apps_data/tagtinker`).
- Seules les étiquettes IR correspondant aux chiffres 13–16 du code-barres à 17 caractères fonctionnent (les étiquettes RF 2,4 GHz comme VUSION/Hanshow ne sont pas prises en charge ; `+ Scan NFC` ne distingue pas IR et RF).
- Avertissement : beaucoup d'étiquettes IR stockent firmware et adresse en RAM volatile — retirer ou vider la pile peut effacer l'étiquette définitivement.
- Branchez en option un compagnon UART sur `TX` (`pin 13`) / `RX` (`pin 14`).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/i12bp8/TagTinker)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← Toutes les applications des packs](/fr/apps/pack/)
