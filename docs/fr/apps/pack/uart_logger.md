---
title: "UART Logger"
description: "Enregistre les données UART (USART/LPUART) sur la carte SD en texte ou en hexadécimal."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Enregistre les données UART (USART/LPUART) sur la carte SD en texte ou en hexadécimal.

![Capture d'écran de UART Logger sur Flipper Zero](/pack/screens/uart_logger.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UART` |
| **Chemin SD** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Auteur** | 2p4g0 |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez l'UART en logique 3,3 V : USART appareil `TX`→`pin 14` (`RX`) et `RX`→`pin 13` (`TX`), ou LPUART `TX`→`pin 16` et `RX`→`pin 15`, plus `GND` (`pin 8` ou `18`).
- Ouvrez `Apps → GPIO → UART → UART Logger` et réglez `Baudrate` (`9600`–`921600`, `115200` par défaut), `Pins`, `Mode` (`Text` ou `Hex` sur 16 octets) et le dossier `Save in`.
- Sélectionnez `Start` pour lancer l'enregistrement automatique dans `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (ou votre dossier SD choisi).
- Sur l'écran journal, appuyez sur `OK` pour mettre en pause/reprendre, `Up`/`Down` pour faire défiler l'historique et `Back` pour arrêter et choisir de conserver ou non le fichier.

## Notes du pack

Enregistre les données UART (USART/LPUART) dans `apps_data` en texte ou en hexadécimal.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/2p4g0/flipper-uart-logger)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Toutes les applications des packs](/fr/apps/pack/)
