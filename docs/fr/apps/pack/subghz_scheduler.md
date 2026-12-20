---
title: "Sub-GHz Scheduler"
description: "Envoie un signal Sub-GHz unique ou répété à un intervalle donné."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Envoie un signal Sub-GHz unique ou répété à un intervalle donné.

![Capture d'écran de Sub-GHz Scheduler sur Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Auteur** | Patrick Edwards |
| **Version** | `3.5` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/subghz_scheduler) |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Sub-GHz Scheduler` et choisissez `New Schedule` (ou `Load Schedule` pour les fichiers `.sch` dans `/ext/subghz_scheduler`).
- Sélectionnez un fichier `.sub` ou une liste `.txt` et définissez l'intervalle `H:M:S` (`Left`/`Right` pour le champ, `Up`/`Down` pour la valeur, `OK` pour enregistrer).
- Configurez la base de temps (`Relative`/`Precise`), le mode (`Normal`/`Immediate`/`One-Shot`), le nombre d'émissions (`x1`–`x6`) et le délai avant démarrage.

## Notes du pack

Refonte par @xMasterX pour fonctionner avec tous les types de clés.

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Toutes les applications des packs](/fr/apps/pack/)
