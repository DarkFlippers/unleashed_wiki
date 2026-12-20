---
title: "Seos Compatible"
description: "Lecteur/émulateur compatible Seos."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Lecteur/émulateur compatible Seos.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Sous-dossier** | `Access` |
| **Chemin SD** | `/ext/apps/NFC/Access/seos.fap` |
| **Auteur** | bettse |
| **Version** | `1.4` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/seos) |

## Utilisation

- Ouvrez `Apps → NFC → Access → Seos Compatible` et choisissez `Read NFC`, `Start BLE Reader`, `Saved` ou `Saved (Seader)`.
- Exécutez `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` ou `Inspect` sur un identifiant chargé.
- Pour du matériel externe, câblez `UART (TX 13 / RX 14)` ou `LPUART (C0 / C1)` avec `5V GPIO (pin 1)` ; les fichiers `.txt` Seader se chargent depuis `/ext/apps_data/seader`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/bettse/seos_compatible)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Toutes les applications des packs](/fr/apps/pack/)
