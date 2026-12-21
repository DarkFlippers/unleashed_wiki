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

![Snimka zaslona aplikacije UART Logger na Flipper Zero](/pack/screens/uart_logger.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite 3.3V-logički UART: USART `TX` uređaja→`pin 14` (`RX`) i `RX`→`pin 13` (`TX`), ili LPUART `TX`→`pin 16` i `RX`→`pin 15`, uz `GND` (`pin 8` ili `18`).
- Otvorite `Apps → GPIO → UART → UART Logger` i postavite `Baudrate` (`9600`–`921600`, zadano `115200`), `Pins`, `Mode` (`Text` ili 16-bajtni `Hex`) i mapu `Save in`.
- Odaberite `Start` za automatsko snimanje u `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (ili odabranu mapu na SD kartici).
- Na zaslonu zapisa pritisnite `OK` za pauzu/nastavak, `Up`/`Down` za pomicanje povijesti i `Back` za zaustavljanje te odluku o zadržavanju datoteke.

## Napomene paketa

Zapisuje UART (USART/LPUART) podatke u `apps_data` u tekstualnom ili HEX formatu.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/2p4g0/flipper-uart-logger)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
