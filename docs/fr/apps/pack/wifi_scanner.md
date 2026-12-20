---
title: "[WiFi] Scanner"
description: "Interface de module scanner Wi-Fi, basée sur ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Interface de module scanner Wi-Fi, basée sur ESP8266.

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Auteur** | @SequoiaSan & @xMasterX |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un module scanner Wi-Fi ESP8266 compatible via UART (`TX 13` / `RX 14`) et GPIO `5V` (broche 1).
- Ouvrez `Apps → GPIO → ESP32 → [WiFi] Scanner` pour scanner et afficher les réseaux sans fil à proximité.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/esp32)

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Toutes les applications des packs](/fr/apps/pack/)
