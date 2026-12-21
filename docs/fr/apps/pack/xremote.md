---
title: "Cross Remote"
description: "Envoie plusieurs commandes en un seul clic."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Envoie plusieurs commandes en un seul clic.

![Capture d'écran de Cross Remote sur Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/xremote.fap` |
| **Auteur** | Leedave |
| **Version** | `3.5` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → Cross Remote`, choisissez `New Command Chain` et enchaînez des étapes `Infrared` (`.ir` depuis `/ext/infrared`), `SubGhz` (`.sub`) et `Pause`.
- Exécutez ou gérez les chaînes enregistrées dans `/ext/apps_data/xremote` via `Run Saved Command` ou `Edit / Delete Command`.
- Configurez `IR time ms`, `SubG. time ms` (signaux encodés uniquement ; les RAW jouent en entier), `Loop transmit`, `LED FX` et `External IR & 5V on GPIO` (`pin 1`) dans Settings.
- Avertissement : déplacer, renommer ou supprimer des fichiers `.sub` référencés casse les étapes Sub-GHz des chaînes de commandes existantes.

## Notes du pack

Télécommande macro en un clic : envoie plusieurs commandes IR/Sub-GHz.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/leedave/flipper-zero-cross-remote)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Toutes les applications des packs](/fr/apps/pack/)
