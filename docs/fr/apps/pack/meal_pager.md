---
title: "Restaurant Pager Trigger"
description: "Déclenche des bipeurs de restaurant par force brute, utile pour vérifier s'ils fonctionnent toujours."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Déclenche des bipeurs de restaurant par force brute, utile pour vérifier s'ils fonctionnent toujours.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Auteur** | leedave |
| **Version** | `1.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Restaurant Pager Trigger` et configurez `Pager Type:`, `Signal Repeat`, `Set First/Last Station` et `Set First/Last Pager` dans `Settings`.
- Choisissez `Send Data` pour émettre des déclenchements de test sur la plage sélectionnée (`5V GPIO (pin 1)` est pris en charge pour les cartes RF externes).
- Les données de l'application et fichiers `.sub` sont stockés dans `/ext/apps_data/meal_pager` et `/ext/subghz`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/leedave/flipper-zero-meal-pager)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Toutes les applications des packs](/fr/apps/pack/)
