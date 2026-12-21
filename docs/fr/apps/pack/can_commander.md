---
title: "CAN Commander"
description: "Boîte à outils de diagnostic et d'analyse de bus CAN pour modules externes MCP2515/CAN : capture de trames, envoi de messages et inspection du trafic."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Boîte à outils de diagnostic et d'analyse de bus CAN pour modules externes MCP2515/CAN : capture de trames, envoi de messages et inspection du trafic.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/can_commander.fap` |
| **Auteur** | MatthewKuKanich |
| **Version** | `2.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez une carte ESP32 CAN Commander (Rabbit Labs double bus, ou montage DIY ESP32-S3 + `SN65HVD230` pour `CAN0` et `MCP2517FD`/`MCP2518FD`/`MCP2515` en option pour `CAN1`) via UART (`TX` 13 / `RX` 14) et `5V` (broche 1).
- Ouvrez `Apps → GPIO → CAN Commander` pour configurer les bus `CAN0`/`CAN1` et les filtres, afficher les tableaux de bord en direct, envoyer des requêtes OBD-II ou rejouer/injecter des trames CAN (un seul outil actif à la fois).
- Stockez les réglages `.cfg`, profils de décodage DBC (`.dbcprof`) et profils Smart Injection (`.injprof`) dans `/ext/apps_data/can_commander/`.
- Le firmware ESP32 expose aussi les mêmes outils via le port série USB ou une CLI TCP Wi-Fi optionnelle (désactivée par défaut).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/MatthewKuKanich/CAN_Commander)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Toutes les applications des packs](/fr/apps/pack/)
