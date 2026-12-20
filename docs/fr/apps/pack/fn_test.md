---
title: "FN Tester"
description: "Testeur pour modules fiscaux (FN/FN-M) de caisses enregistreuses russes."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Testeur pour modules fiscaux (FN/FN-M) de caisses enregistreuses russes.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Auteur** | Igor Danilov |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/fn_test) |

## Utilisation

- Ouvrez `Apps → GPIO → Testers → FN Tester` et suivez le schéma de câblage à l'écran pour connecter un module fiscal FN/FN-M via UART (`TX` 13 / `RX` 14) ou LPUART (`C0`/`C1`).
- Inspectez l'identité du module, son statut fiscal et ses compteurs de durée de vie à l'écran ; les réglages sont enregistrés dans `/ext/apps_data/fn_test/settings.txt`.

## Notes du pack

Banc de test sur UART pour modules fiscaux (FN/FN-M) de caisses enregistreuses russes : identité, statut fiscal, compteurs de durée de vie et schéma de câblage à l'écran.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/polarikus/flipper-zero_fn_tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Toutes les applications des packs](/fr/apps/pack/)
