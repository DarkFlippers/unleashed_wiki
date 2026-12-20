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

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/xremote.fap` |
| **Auteur** | Leedave |
| **Version** | `3.5` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → Infrared → Cross Remote` et sélectionnez `New Command Chain` pour créer une macro multi-étapes.
- Ajoutez des étapes `Infrared` (`.ir` depuis `/ext/infrared`), `SubGhz` (`.sub`) et `Pause`, ajustez `Set Timing`, puis `Save`.
- Utilisez `Run Saved Command` ou `Edit / Delete Command` pour rejouer ou gérer les macros dans `/ext/apps_data/xremote`.
- Prend en charge l'alimentation GPIO 5V (`pin 1`) lors d'émissions via des modules IR ou Sub-GHz externes.

## Notes du pack

Télécommande macro en un clic : envoie plusieurs commandes IR/Sub-GHz.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/leedave/flipper-zero-cross-remote)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Toutes les applications des packs](/fr/apps/pack/)
