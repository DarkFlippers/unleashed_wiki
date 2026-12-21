---
title: "Marauder GUI"
description: "Application compagnon ESP32 Marauder : attaques Wi-Fi/BT, détecteurs et outils réseau via UART."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Application compagnon ESP32 Marauder : attaques Wi-Fi/BT, détecteurs et outils réseau via UART.

![Capture d'écran de Marauder GUI sur Flipper Zero](/pack/screens/marauder_gui.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Auteur** | mel4mi |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez une carte ESP32 Marauder à l'UART du Flipper (`TX` broche 13 → Marauder `RX`, `RX` broche 14 → Marauder `TX`, `GND` commun ; logique `3.3V` à `115200` bauds sans adaptateur de niveau ; `5V` broche 1 pour alimenter la carte).
- Ouvrez `Apps → GPIO → ESP32 → Marauder GUI` pour piloter la CLI série de Marauder via des menus Flipper sans taper de commandes.
- Lancez des scans AP avec `Select APs` multi-cibles, des attaques Wi-Fi (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi Spam, Evil Portal/Karma série, 7 modes BLE spam et détection/usurpation AirTag.
- Profitez de 10 détecteurs en direct (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, lunettes Meta, skimmer BLE, caméra Flock) et de la visionneuse `.pcap` intégrée ; les données sont enregistrées dans `/ext/apps_data/marauder_gui`.

## Notes du pack

Compagnon ESP32 Marauder à menus : capture PCAP sur carte SD avec visionneuse .pcap intégrée, options PMKID, menus GPS, Recon et Outils.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Toutes les applications des packs](/fr/apps/pack/)
