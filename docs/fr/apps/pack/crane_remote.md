---
title: "Telecrane Control"
description: "Envoie des trames forgées vers des télécommandes de grue 2FSK de type Telecrane (848,93 / 850,92 MHz)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Envoie des trames forgées vers des télécommandes de grue 2FSK de type Telecrane (848,93 / 850,92 MHz).

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Auteur** | nmatt0 |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Telecrane Control` et choisissez `Sniff RC` pour capturer une télécommande ou `New RC from Serial` pour en créer une manuellement.
- Sélectionnez un profil enregistré dans `My RCs` pour envoyer des trames 2FSK (848,93/850,92 MHz) ; les profils sont stockés dans `/ext/apps_data/crane_remote` (`5V GPIO (pin 1)` pris en charge).

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/nmatt0/telecrane-contol)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Toutes les applications des packs](/fr/apps/pack/)
