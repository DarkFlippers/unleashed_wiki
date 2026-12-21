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

![UART Logger-Screenshot auf dem Flipper Zero](/pack/screens/uart_logger.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde 3,3V-Logik-UART: USART-Gerät `TX`→`pin 14` (`RX`) & `RX`→`pin 13` (`TX`) oder LPUART `TX`→`pin 16` & `RX`→`pin 15`, plus `GND` (`pin 8` oder `18`).
- Öffne `Apps → GPIO → UART → UART Logger` und stelle `Baudrate` (`9600`–`921600`, Standard `115200`), `Pins`, `Mode` (`Text` oder 16-Byte-`Hex`) sowie `Save in`-Ordner ein.
- Wähle `Start`, um automatisch in `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (oder deinen gewählten SD-Ordner) aufzuzeichnen.
- Im Log-Bildschirm pausiert/setzt `OK` fort, `Up`/`Down` scrollt den Verlauf und `Back` stoppt mit Abfrage, ob die Datei behalten werden soll.

## Pack-Hinweise

Protokolliert UART-(USART/LPUART)-Daten im Text- oder Hex-Format unter `apps_data`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/2p4g0/flipper-uart-logger)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Alle Pack-Apps](/de/apps/pack/)
