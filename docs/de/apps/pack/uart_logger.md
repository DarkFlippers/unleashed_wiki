---
title: "UART Logger"
description: "Protokolliert UART-(USART/LPUART)-Daten im Text- oder Hex-Format auf der SD-Karte."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Protokolliert UART-(USART/LPUART)-Daten im Text- oder Hex-Format auf der SD-Karte.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `UART` |
| **SD-Pfad** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Autor** | 2p4g0 |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde dein serielles Gerät mit Flipper-UART (`TX` 13 / `RX` 14) oder LPUART (`C0`/`C1`).
- Öffne `Apps → GPIO → UART → UART Logger`, wähle Text- oder Hex-Protokollierung und starte mit `Start` die Aufzeichnung eingehender Daten nach `apps_data`.

## Pack-Hinweise

Protokolliert UART-(USART/LPUART)-Daten im Text- oder Hex-Format unter `apps_data`.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/2p4g0/flipper-uart-logger)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Alle Pack-Apps](/de/apps/pack/)
