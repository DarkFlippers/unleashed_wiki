---
title: "YRM100X_PRO"
description: "Boîte à outils de lecture, écriture, clonage et gestion de tags RFID UHF."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Boîte à outils de lecture, écriture, clonage et gestion de tags RFID UHF.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UHF` |
| **Chemin SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Auteur** | @AlexeySmirnov74 |
| **Version** | `1.7` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/yrm100x_pro) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un module UHF YRM100/YRM100X en USART 5 fils (`TX`/`RX` croisés sur `pin 13`/`14`, `VCC` sur `pin 1` `5V`).
- Ouvrez `Apps → GPIO → UHF → YRM100X_PRO`, réglez les options du lecteur dans `Configure` et lancez `Read (Single)`, `Read (Multi)`, `Read Full` ou `Read Forever`.
- Utilisez `Get Info Bank on Tag`, `Check TAG Rewritable` et `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`) pour inspecter, éditer, verrouiller, détruire ou cloner sélectivement les banques EPC, TID, User et Reserved.
- Lancez `Test UMI Auto` pour apprendre les marqueurs réversibles `PC3000`/`PC3400` sur les modèles TID pris en charge ; Clone sonde la taille des banques cibles, vérifie les écritures et annule en cas d'échec.

## Notes du pack

Boîte à outils RFID UHF de lecture, écriture, clonage, verrouillage et désactivation (kill) pour le module YRM100X.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Toutes les applications des packs](/fr/apps/pack/)
