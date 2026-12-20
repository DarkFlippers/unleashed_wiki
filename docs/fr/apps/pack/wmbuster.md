---
title: "wM-Buster"
description: "Écouteur EU wM-Bus : T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, pilotes fabricants. Réception uniquement (RX-only)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Écouteur EU wM-Bus : T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, pilotes fabricants. Réception uniquement (RX-only).

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Auteur** | wm-buster |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Sensors → wM-Buster`, configurez `Mode` (T1/C1/T+C/S1), `Filter`, `Sort by` et `Module` dans `Settings`, puis lancez `Scan` (réception uniquement).
- Ajoutez des clés AES-128 mode 5 dans `Keys` et activez `Log to SD` pour enregistrer les captures dans `/ext/apps_data/wmbuster`.
- En option, connectez une radio externe via `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` avec `5V GPIO (pin 1)`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/i12bp8/wmbuster)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Toutes les applications des packs](/fr/apps/pack/)
