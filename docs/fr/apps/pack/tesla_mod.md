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

![Capture d'écran de Tesla Mod sur Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Auteur** | hypery11 |
| **Version** | `2.16.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Branchez une carte CAN Add-On sur le GPIO du Flipper (`A4`, `A6`, `A7`, `B3`) et connectez-la au bus CAN du véhicule Tesla (Model 3/Y/S/X).
- Ouvrez `Apps → GPIO → Tesla Mod` et sélectionnez `HW3`, `HW4 (FSD V14)` ou Legacy (`HW1`/`HW2`), ou laissez `0x398` détecter automatiquement le matériel.
- Utilisez le tableau de bord BMS en direct, les diagnostics, le suppresseur d'alerte volant, les commandes véhicule (`Hazard Lights`, `Auto Wipers Off`) ou `TLSSC Restore` (`0x331`).
- Note : les fonctions FSD nécessitent une licence Tesla FSD active (pas les outils hors FSD), et les modifications CAN exposent à un risque de bannissement par VIN ; les captures sont enregistrées dans `/ext/apps_data/tesla_mod/captures`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/hypery11/flipper-tesla-fsd)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Toutes les applications des packs](/fr/apps/pack/)
