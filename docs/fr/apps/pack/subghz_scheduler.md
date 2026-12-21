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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/shalebridge/flipper-subghz-scheduler" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Sub-GHz Scheduler` et choisissez `New Schedule` ou `Load Schedule` (fichiers `.sch` dans `/ext/subghz_scheduler`).
- Choisissez un fichier `.sub` ou une playlist `.txt` et réglez `H:M:S` (`00:00:01`–`99:59:59`) : `Left`/`Right` choisissent le champ, `Up`/`Down` changent la valeur, `OK` enregistre, `Back` annule.
- Réglez la cadence (`Relative` fin-à-début ou `Precise` début-à-début), le mode (`Normal`/`Immediate`/`One-Shot`), le nombre d'émissions (`x1`–`x6`), le délai (`0–1000 ms`, pas de `50 ms`) et la radio.
- Pour les playlists `.txt`, réglez `Step` sur `All` ou `One` avec planification `Uniform`, `Per Line` (`00:00:00` groupe les lignes) ou horaire quotidien `Time` (`HH:MM:SS`).

## Notes du pack

Refonte par @xMasterX pour fonctionner avec tous les types de clés.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Toutes les applications des packs](/fr/apps/pack/)
