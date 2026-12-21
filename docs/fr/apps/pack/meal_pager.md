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

![Capture d'écran de Restaurant Pager Trigger sur Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Auteur** | leedave |
| **Version** | `1.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Restaurant Pager Trigger` ; dans `Settings`, choisissez un `Pager Type:`, `Signal Repeat` (`1`–`10` ; `0` n'envoie rien), `First/Last Station` (≤10 rec.) et `First/Last Pager` (`0`–`31` typiquement).
- Choisissez `Send Data` pour transmettre sur la plage définie (`5V` GPIO broche 1 pris en charge pour cartes RF externes) ; LED jaune clignotante = génération des codes, LED violette clignotante = émission.
- Gardez des plages station/bipeur réduites pour ne pas saturer la RAM avec les signaux générés ; les données et fichiers `.sub` sont stockés dans `/ext/apps_data/meal_pager` et `/ext/subghz`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/leedave/flipper-zero-meal-pager)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Toutes les applications des packs](/fr/apps/pack/)
