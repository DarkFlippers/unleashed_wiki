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

![Capture d'écran de Seos Compatible sur Flipper Zero](/pack/screens/seos.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Access → Seos Compatible` et choisissez `Read NFC`, `Start BLE Reader`, `Saved` ou `Saved (Seader)`.
- Lancez `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` ou `Inspect` sur un justificatif chargé.
- Utilise par défaut des clés nulles (`00`) et l'OID ADF `030107090000000000` ; placez `keys.txt` dans `/ext/apps_data/seos/` pour charger automatiquement vos clés personnalisées.
- Ajoutez d'autres jeux `*_keys.txt` dans `/ext/apps_data/seos/` et sélectionnez-les via Key Switcher ; les fichiers `.txt` Seader se chargent depuis `/ext/apps_data/seader`.
- Pour du matériel externe, câblez `UART` (`TX` broche 13 / `RX` broche 14) ou `LPUART` (`C0` / `C1`) avec GPIO `5V` (`pin 1`).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bettse/seos_compatible)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Toutes les applications des packs](/fr/apps/pack/)
