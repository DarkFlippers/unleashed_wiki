---
title: "Nearby Files"
description: "Explorateur de fichiers avec GPS affichant les fichiers triés par distance depuis votre position actuelle."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Explorateur de fichiers avec GPS affichant les fichiers triés par distance depuis votre position actuelle.

![Capture d'écran de Nearby Files sur Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `GPS` |
| **Chemin SD** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Auteur** | Stichoza |
| **Version** | `1.8` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/nearby_files) |

## Utilisation

- Ouvrez `Apps → GPIO → GPS → Nearby Files` et choisissez `UART module (NMEA)` ou `Companion app (RPC)` avec le débit en bauds correspondant.
- Pour un GPS UART, reliez `3.3V` (broche 9), `GND` (broche 11), `TX 13` au RX du GPS et `RX 14` au TX du GPS (réglez `Listen UART` sur `None` en cas d'instabilité).
- Parcourez les fichiers géolocalisés `.sub`, `.nfc`, `.rfid` et `.ibtn` triés par distance, puis cliquez sur une entrée pour lancer son application native.

## Notes du pack

Avec option d'ajout de fichier et réglages de débit en bauds GPS.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/apps/nearby-files)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Stichoza/flipper-nearby-files)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/nearby_files)
- [← Toutes les applications des packs](/fr/apps/pack/)
