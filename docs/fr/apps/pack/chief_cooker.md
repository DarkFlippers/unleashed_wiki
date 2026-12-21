---
title: "Chief Cooker"
description: "Utilitaire Sub-GHz pour interagir avec des thermoplongeurs / appareils de cuisine compatibles à télécommande RF."
pack: extra
category: "Sub-GHz"
appid: "chief_cooker"
lastUpdated: false
original: ["https://github.com/denr01/FZ-ChiefCooker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker"]
---
# Chief Cooker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/chief_cooker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Utilitaire Sub-GHz pour interagir avec des thermoplongeurs / appareils de cuisine compatibles à télécommande RF.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/chief_cooker.fap` |
| **Auteur** | Denr01 |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/denr01/FZ-ChiefCooker" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Chief Cooker` pour recevoir, décoder, modifier et transmettre des signaux de bipeurs de restaurant (ex. Retekess T111, iBells ZJ-68).
- Les signaux capturés décodent le numéro de station, le numéro de bipeur et l'action (`Ring`/`Mute`/etc.) ; changez d'encodage en temps réel si la détection automatique échoue.
- Modifiez le numéro de bipeur ou l'action pour renvoyer vers un seul bipeur ou faire sonner tous les bipeurs à la fois, et enregistrez des stations nommées par catégorie.
- Les stations et réglages sont stockés dans `/ext/apps_data/chief_cooker/stations` et `config.fff` ; prend en charge un module `CC1101` externe (`5V GPIO` broche 1) pour une portée accrue.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/denr01/FZ-ChiefCooker)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker)
- [← Toutes les applications des packs](/fr/apps/pack/)
