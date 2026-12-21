---
title: "UART Terminal"
description: "Controlla vari dispositivi tramite l'interfaccia UART di Flipper Zero."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Controlla vari dispositivi tramite l'interfaccia UART di Flipper Zero.

![Screenshot di UART Terminal su Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `UART` |
| **Percorso SD** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Autore** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Versione** | `1.7` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/uart_terminal) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/cool4uma/UART_Terminal/tree/main" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega la UART incrociata: Flipper `pin 13` (`TX`) → `RX` dispositivo, `pin 14` (`RX`) → `TX` dispositivo e `pin 8`/`18` (`GND`) → `GND` (evita di collegare a caldo l'alimentazione da `3V3` `pin 9`).
- Apri `Apps → GPIO → UART → UART Terminal`, configura baud rate e pin UART e monitora i log in ingresso in modalità testo o esadecimale.
- Invia comandi di testo, AT, rapidi o esadecimali grezzi tramite la tastiera console integrata (tieni premuti i tasti per simboli extra).

## Note del pacchetto

Nuova modalità e altri miglioramenti di @rnadyrshin.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
