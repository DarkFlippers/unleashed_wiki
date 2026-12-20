---
title: "UART Logger"
description: "Zapisuje UART (USART/LPUART) podatke na SD karticu u tekstualnom ili HEX formatu."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Zapisuje UART (USART/LPUART) podatke na SD karticu u tekstualnom ili HEX formatu.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UART` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Autor** | 2p4g0 |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite svoj serijski uređaj na Flipper UART (`TX` 13 / `RX` 14) ili LPUART (`C0`/`C1`).
- Otvorite `Apps → GPIO → UART → UART Logger`, odaberite tekstualno ili heksadecimalno zapisivanje i pokrenite `Start` za snimanje dolaznih podataka u `apps_data`.

## Napomene paketa

Zapisuje UART (USART/LPUART) podatke u `apps_data` u tekstualnom ili HEX formatu.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/2p4g0/flipper-uart-logger)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
