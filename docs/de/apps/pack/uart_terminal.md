---
title: "UART Terminal"
description: "Steuere verschiedene Geräte über die UART-Schnittstelle des Flipper Zero."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Steuere verschiedene Geräte über die UART-Schnittstelle des Flipper Zero.

![UART Terminal-Screenshot auf dem Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `UART` |
| **SD-Pfad** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Autor** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Version** | `1.7` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/uart_terminal) |

## Verwendung

- Verbinde dein serielles Gerät mit Flipper-UART (`TX 13` / `RX 14` oder dem alternativen UART-Pinpaar) und `GND`.
- Öffne `Apps → GPIO → UART → UART Terminal`, wähle Baudrate und UART-Pins und lies Live-Daten im Text- oder Hex-Modus.
- Sende Textbefehle, AT-Befehle, Schnellbefehle oder rohe Hex-Binärpakete direkt aus dem Terminal.

## Pack-Hinweise

Neuer Modus und weitere Verbesserungen von @rnadyrshin.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/uart_terminal)
- [← Alle Pack-Apps](/de/apps/pack/)
