---
title: "UART Terminal"
description: "Controla distintos dispositivos mediante la interfaz UART de Flipper Zero."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Controla distintos dispositivos mediante la interfaz UART de Flipper Zero.

![Captura de pantalla de UART Terminal en Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `UART` |
| **Ruta en SD** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Autor** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Versión** | `1.7` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/uart_terminal) |

## Cómo usarla

- Conecta tu dispositivo serie al UART del Flipper (`TX 13` / `RX 14` o el par de pines UART alternativo) y a `GND`.
- Abre `Apps → GPIO → UART → UART Terminal`, elige la velocidad en baudios y los pines UART, y lee datos en directo en modo texto o hexadecimal.
- Envía comandos de texto, comandos AT, comandos rápidos o paquetes binarios hexadecimales directamente desde la terminal.

## Notas del paquete

Nuevo modo y otras mejoras por @rnadyrshin.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
