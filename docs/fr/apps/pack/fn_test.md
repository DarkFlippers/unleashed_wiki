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

![Capture d'écran de FN Tester sur Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Auteur** | Igor Danilov |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/fn_test) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un lecteur fiscal FN/FN-M à l'UART du Flipper : `TX` (broche 13), `RX` (broche 14), `GND` et `+3.3V` (ou LPUART `C0`/`C1`) ; la détection d'extension est désactivée pendant l'exécution tandis que les journaux USB restent actifs.
- Ouvrez `Apps → GPIO → Testers → FN Tester` (choisissez EN/RU au premier lancement ou via `Language / Язык` ; enregistré dans `/ext/apps_data/fn_test/settings.txt`) et consultez le schéma de brochage intégré si besoin.
- Lit le numéro de série FN, l'étape de cycle de vie, les numéros de poste/reçu, l'état OFD, les versions FFD, le type MGM vs production, la mémoire restante 5 ans/30 jours et les indicateurs d'alerte.
- Parcourez les résultats avec `Up`/`Down` (lignes), `Left`/`Right` (pages ou boutons de confirmation), `OK` (ouvrir/confirmer) et `Back` (retour) ; l'effacement de lecteur de test MGM (`60 16`) exige confirmation et ne peut être interrompu (~30 s).

## Notes du pack

Banc de test sur UART pour modules fiscaux (FN/FN-M) de caisses enregistreuses russes : identité, statut fiscal, compteurs de durée de vie et schéma de câblage à l'écran.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/polarikus/flipper-zero_fn_tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Toutes les applications des packs](/fr/apps/pack/)
