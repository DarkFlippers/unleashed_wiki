---
title: "NFC Canary"
description: "Détecteur passif de lecture NFC illicite : déclenche une alarme lorsqu'un lecteur interroge l'appareil."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Détecteur passif de lecture NFC illicite : déclenche une alarme lorsqu'un lecteur interroge l'appareil.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Auteur** | antitree |
| **Version** | `0.2` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → NFC → NFC Canary` et placez le Flipper Zero là où vous souhaitez détecter des lecteurs NFC actifs.
- Attendez une alerte dès qu'un lecteur externe interroge l'appareil ; les événements sont enregistrés dans `/ext/apps_data/nfc_canary/events.csv`.

## Notes du pack

Détecteur passif de skimming NFC : déclenche une alarme lorsqu'un lecteur interroge l'appareil.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/antitree/nfc_canary)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Toutes les applications des packs](/fr/apps/pack/)
