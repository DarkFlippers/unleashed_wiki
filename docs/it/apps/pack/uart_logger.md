---
title: "UART Logger"
description: "Registra i dati UART (USART/LPUART) su scheda SD in formato testo o esadecimale."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Registra i dati UART (USART/LPUART) su scheda SD in formato testo o esadecimale.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `UART` |
| **Percorso SD** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Autore** | 2p4g0 |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega il dispositivo seriale alla UART di Flipper (`TX` 13 / `RX` 14) o alla LPUART (`C0`/`C1`).
- Apri `Apps → GPIO → UART → UART Logger`, scegli le opzioni di registrazione in testo o esadecimale e seleziona `Start` per salvare i dati in ingresso in `apps_data`.

## Note del pacchetto

Registra i dati UART (USART/LPUART) in `apps_data` in formato testo o esadecimale.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/2p4g0/flipper-uart-logger)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
