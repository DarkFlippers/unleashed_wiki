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

- Connectez une carte ESP32 flashée avec le firmware Marauder via UART (`TX` 13 / `RX` 14) et 5V (broche 1).
- Ouvrez `Apps → GPIO → ESP32 → Marauder GUI` pour accéder aux menus attaques Wi-Fi/BT, détecteurs, PMKID, Recon, GPS et Tools.
- Enregistrez les captures `.pcap` sur la carte SD et inspectez-les avec la visionneuse `.pcap` intégrée ; les données sont stockées dans `/ext/apps_data/marauder_gui`.

## Notes du pack

Compagnon ESP32 Marauder à menus : capture PCAP sur carte SD avec visionneuse .pcap intégrée, options PMKID, menus GPS, Recon et Outils.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Toutes les applications des packs](/fr/apps/pack/)
