---
title: "UART Logger"
description: "Registra datos UART (USART/LPUART) en la tarjeta SD en texto o hexadecimal."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Registra datos UART (USART/LPUART) en la tarjeta SD en texto o hexadecimal.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `UART` |
| **Ruta en SD** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Autor** | 2p4g0 |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta tu dispositivo serie al UART del Flipper (`TX` 13 / `RX` 14) o LPUART (`C0`/`C1`).
- Abre `Apps → GPIO → UART → UART Logger`, elige registro en texto o hexadecimal y selecciona `Start` para grabar los datos entrantes en `apps_data`.

## Notas del paquete

Registra datos UART (USART/LPUART) en `apps_data` en texto o hexadecimal.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/2p4g0/flipper-uart-logger)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
