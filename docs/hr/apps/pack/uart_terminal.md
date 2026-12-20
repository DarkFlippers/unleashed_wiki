---
title: "UART Terminal"
description: "Upravljajte raznim uređajima putem Flipper Zero UART sučelja."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Upravljajte raznim uređajima putem Flipper Zero UART sučelja.

![Snimka zaslona aplikacije UART Terminal na Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `UART` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Autor** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Verzija** | `1.7` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/uart_terminal) |

## Kako koristiti

- Spojite svoj serijski uređaj na Flipper UART (`TX 13` / `RX 14` ili zamjenski par UART pinova) i `GND`.
- Otvorite `Apps → GPIO → UART → UART Terminal`, odaberite brzinu prijenosa i UART pinove te čitajte podatke uživo u tekstualnom ili heksadecimalnom načinu.
- Šaljite tekstualne naredbe, AT naredbe, brze naredbe ili sirove heksadecimalne binarne pakete izravno iz terminala.

## Napomene paketa

Novi način rada i druga poboljšanja autora @rnadyrshin.

## Kako preuzeti

Predinstalirano u zadanoj Unleashed inačici i e inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Flipper Lab katalog](https://lab.flipper.net/apps/uart_terminal)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
