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

- Connectez un module externe MCP2515/CAN à l'UART du Flipper (`TX` 13 / `RX` 14) et au 5V (broche 1) selon besoin.
- Ouvrez `Apps → GPIO → CAN Commander` pour configurer les paramètres et filtres `CAN0`/`CAN1`, surveiller le trafic ou injecter des octets personnalisés.
- Gérez les profils `.cfg`, configurations DBC et ensembles de slots dans `/ext/apps_data/can_commander/`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/MatthewKuKanich/CAN_Commander)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Toutes les applications des packs](/fr/apps/pack/)
