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

- Connectez votre périphérique série à l'UART (`TX` 13 / `RX` 14) ou au LPUART (`C0`/`C1`) du Flipper.
- Ouvrez `Apps → GPIO → UART → UART Logger`, choisissez les options d'enregistrement texte ou hexadécimal, puis sélectionnez `Start` pour sauvegarder les données entrantes dans `apps_data`.

## Notes du pack

Enregistre les données UART (USART/LPUART) dans `apps_data` en texte ou en hexadécimal.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/2p4g0/flipper-uart-logger)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Toutes les applications des packs](/fr/apps/pack/)
