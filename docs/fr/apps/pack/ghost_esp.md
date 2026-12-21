---
title: "Ghost ESP"
description: "Application compagnon pour le firmware Ghost ESP sur carte ESP32 externe : balayage Wi-Fi et BLE, attaques et outils de paquets."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Application compagnon pour le firmware Ghost ESP sur carte ESP32 externe : balayage Wi-Fi et BLE, attaques et outils de paquets.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Auteur** | bolknote |
| **Version** | `1.8.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/hangman) |

## Utilisation

- Connectez une carte ESP32 exécutant le firmware Ghost ESP via UART (`TX` 13 / `RX` 14) ou LPUART (`C0`/`C1`), avec 5V (broche 1) si nécessaire.
- Ouvrez `Apps → GPIO → ESP32 → Ghost ESP` pour utiliser `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer` et `IoT Control`.
- Placez le HTML du portail dans `/ext/apps_data/ghost/html` ; les journaux, captures et `settings.ini` se trouvent dans `/ext/apps_data/ghost_esp/`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Toutes les applications des packs](/fr/apps/pack/)
