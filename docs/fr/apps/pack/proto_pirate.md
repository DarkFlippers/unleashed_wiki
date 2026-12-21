---
title: "ProtoPirate"
description: "Décode les signaux Sub-GHz de télécommandes automobiles."
pack: base
category: "Sub-GHz"
appid: "proto_pirate"
lastUpdated: false
original: ["https://github.com/RocketGod-git/ProtoPirate", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate"]
---
# ProtoPirate

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/proto_pirate.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Décode les signaux Sub-GHz de télécommandes automobiles.

![Capture d'écran de ProtoPirate sur Flipper Zero](/pack/screens/proto_pirate.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/proto_pirate.fap` |
| **Auteur** | RocketGod |
| **Version** | `4.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/RocketGod-git/ProtoPirate" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → ProtoPirate` et choisissez un préréglage de réception AM ou FM correspondant à votre clé automobile cible (prend en charge Chrysler, Fiat, Ford, Honda, Kia, Mazda, PSA, Renault, Subaru, Suzuki, VW, etc.).
- Appuyez sur le bouton de la clé près du Flipper (CC1101 interne ou externe) pour décoder et analyser les trames à code tournant sur 315 / 433,92 / 434,25 MHz.
- La transmission est désactivée par défaut afin d'éviter de désynchroniser accidentellement votre clé ; retrouvez les captures enregistrées dans `/ext/apps_data/proto_pirate/saved`.

## Notes du pack

Boîte à outils d'analyse de télécommandes pouvant décoder et déchiffrer des clés (sans émulation).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/RocketGod-git/ProtoPirate)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate)
- [← Toutes les applications des packs](/fr/apps/pack/)
