---
title: "Evil Portal"
description: "Crée un point d'accès Wi-Fi avec portail captif malveillant."
pack: extra
category: "GPIO"
appid: "evil_portal"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal"]
---
# Evil Portal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/evil_portal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Crée un point d'accès Wi-Fi avec portail captif malveillant.

![Capture d'écran de Evil Portal sur Flipper Zero](/pack/screens/evil_portal.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/evil_portal.fap` |
| **Auteur** | bigbrodude6119 |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/hangman) |

## Utilisation

- Connectez une carte ESP32 flashée pour Evil Portal via UART (`TX` 13 / `RX` 14) et 5V (broche 1).
- Placez les fichiers HTML et de configuration du portail dans `/ext/apps_data/evil_portal`.
- Ouvrez `Apps → GPIO → ESP32 → Evil Portal` pour démarrer le point d'accès du portail captif et surveiller les saisies capturées.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Toutes les applications des packs](/fr/apps/pack/)
