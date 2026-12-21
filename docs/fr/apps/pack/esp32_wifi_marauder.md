---
title: "[ESP32] WiFi Marauder"
description: "Nécessite une carte de développement connectée exécutant le firmware Marauder. Consultez les instructions d'installation d'UberGuidoZ ici."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Nécessite une carte de développement connectée exécutant le firmware Marauder. Consultez les instructions d'installation d'UberGuidoZ ici.

![Capture d'écran de [ESP32] WiFi Marauder sur Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Auteur** | 0xchocolate |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## Utilisation

- Connectez une carte ESP32 exécutant le firmware Marauder via UART (`TX 13` / `RX 14`) et GPIO `5V` (broche 1).
- Ouvrez `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, lancez `Scan` et `Select`, puis démarrez des tâches `Sniff`, `Deauth`, `Probe` ou `Beacon`.
- Enregistrez les journaux de console ou captures `.pcap` directement sur la carte SD avec un build Marauder compilé avec `WRITE_PACKETS_SERIAL`.

## Notes du pack

Enregistrement des fichiers .pcap sur la microSD du Flipper par tcpassos -> Uniquement avec un build personnalisé de Marauder (il faut décommenter "#define WRITE_PACKETS_SERIAL" dans configs.h du firmware Marauder et compiler le firmware pour la carte Wi-Fi). Ou téléchargez le build précompilé -> Télécharger esp32_marauder_ver_flipper_sd_serial.bin.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/gpio/esp32)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← Toutes les applications des packs](/fr/apps/pack/)
