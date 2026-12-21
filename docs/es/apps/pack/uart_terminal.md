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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/cool4uma/UART_Terminal/tree/main" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta UART cruzado: Flipper `pin 13` (`TX`) → `RX` del dispositivo, `pin 14` (`RX`) → `TX` del dispositivo y `pin 8`/`18` (`GND`) → `GND` (evita conectar alimentación en caliente desde `3V3` `pin 9`).
- Abre `Apps → GPIO → UART → UART Terminal`, configura la velocidad en baudios y los pines UART, y supervisa los registros entrantes en modo texto o hexadecimal.
- Envía texto, comandos AT, rápidos o hexadecimales sin procesar con el teclado de consola integrado (mantén teclas para escribir símbolos extra).

## Notas del paquete

Nuevo modo y otras mejoras por @rnadyrshin.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
