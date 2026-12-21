---
title: "RC2014 ColecoVision"
description: "Interface avec un ordinateur rétro RC2014 ColecoVision via le connecteur GPIO du Flipper Zero."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Interface avec un ordinateur rétro RC2014 ColecoVision via le connecteur GPIO du Flipper Zero.

![Capture d'écran de RC2014 ColecoVision sur Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/coleco.fap` |
| **Auteur** | ezod |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Nécessite un RC2014 équipé d'une carte vidéo `TMS9918A`, d'une carte son `SN76489`, d'un module RC2014 de port manette ColecoVision (8 lignes de données + sélection de mode) et d'une carte de multiplexage GPIO pour Flipper.
- Connectez l'interface de multiplexage GPIO au connecteur GPIO du Flipper Zero (broches GPIO configurables et `5V` sur la broche 1) ; les modules ROM paginables d'origine doivent être modifiés pour les adresses de ports ColecoVision.
- Ouvrez `Apps → GPIO → RC2014 ColecoVision` pour utiliser le Flipper Zero comme manette ColecoVision sur le RC2014.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← Toutes les applications des packs](/fr/apps/pack/)
