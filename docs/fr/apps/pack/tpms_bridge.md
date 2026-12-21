---
title: "TPMS Bridge"
description: "Lit les capteurs de pression des pneus automobiles : 39 protocoles, pression, température et signal."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Lit les capteurs de pression des pneus automobiles : 39 protocoles, pression, température et signal.

![Capture d'écran de TPMS Bridge sur Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Auteur** | Vishov Vladimir |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/tpms_bridge) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Sensors → TPMS Bridge` pour scanner simultanément 39 protocoles TPMS automobiles via le CC1101.
- Consultez les capteurs détectés avec leurs niveaux de signal à l'écran et ouvrez toute entrée pour lire pression, température et détails.
- Les trames décodées sont aussi diffusées en JSON ligne par ligne sur la CLI USB pour le traçage sur ordinateur et l'export CSV.
- Note : Jeep/Citroën et Schrader 3039/Subaru SMD3MA4 partagent des formats de trames proches pouvant modifier l'échelle de la pression affichée.

## Notes du pack

Lit les capteurs de pression des pneus TPMS.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/tpms_bridge)
- [← Toutes les applications des packs](/fr/apps/pack/)
