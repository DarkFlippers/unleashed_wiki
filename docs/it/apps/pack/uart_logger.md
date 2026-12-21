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

![Screenshot di UART Logger su Flipper Zero](/pack/screens/uart_logger.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una UART a logica 3.3V: USART `TX` dispositivo→`pin 14` (`RX`) e `RX`→`pin 13` (`TX`), oppure LPUART `TX`→`pin 16` e `RX`→`pin 15`, più `GND` (`pin 8` o `18`).
- Apri `Apps → GPIO → UART → UART Logger` e imposta `Baudrate` (`9600`–`921600`, predefinito `115200`), `Pins`, `Mode` (`Text` o `Hex` a 16 byte) e la cartella `Save in`.
- Seleziona `Start` per iniziare la registrazione automatica in `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (o nella cartella SD scelta).
- Nella schermata log premi `OK` per mettere in pausa/riprendere, `Up`/`Down` per scorrere la cronologia e `Back` per fermare scegliendo se conservare il file.

## Note del pacchetto

Registra i dati UART (USART/LPUART) in `apps_data` in formato testo o esadecimale.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/2p4g0/flipper-uart-logger)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
