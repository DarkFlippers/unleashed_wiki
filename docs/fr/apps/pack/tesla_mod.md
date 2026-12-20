---
title: "Tesla Mod"
description: "Boîte à outils bus CAN Tesla : contournement du blocage régional FSD, suppression des alertes volant, tableau de bord BMS et plus encore. Nécessite un module CAN."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Boîte à outils bus CAN Tesla : contournement du blocage régional FSD, suppression des alertes volant, tableau de bord BMS et plus encore. Nécessite un module CAN.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Auteur** | hypery11 |
| **Version** | `2.16.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez une carte d'extension CAN aux broches GPIO du Flipper (`A4`, `A6`, `A7`, `B3`) et reliez-la au bus CAN du véhicule.
- Ouvrez `Apps → GPIO → Tesla Mod`, choisissez `HW3` ou `HW4 (FSD V14)`, et utilisez le tableau de bord BMS ou les commandes véhicule (`Hazard Lights`, `Auto Wipers Off`, etc.).
- Les captures (`.bin`, `.json`) sont stockées dans `/ext/apps_data/tesla_mod/captures`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/hypery11/flipper-tesla-fsd)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Toutes les applications des packs](/fr/apps/pack/)
