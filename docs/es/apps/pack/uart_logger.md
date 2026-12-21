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

![Captura de pantalla de UART Logger en Flipper Zero](/pack/screens/uart_logger.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta UART con lógica 3.3V: USART del dispositivo `TX`→`pin 14` (`RX`) y `RX`→`pin 13` (`TX`), o LPUART `TX`→`pin 16` y `RX`→`pin 15`, más `GND` (`pin 8` o `18`).
- Abre `Apps → GPIO → UART → UART Logger` y configura `Baudrate` (`9600`–`921600`, por defecto `115200`), `Pins`, `Mode` (`Text` o `Hex` de 16 bytes) y carpeta `Save in`.
- Selecciona `Start` para iniciar la grabación automática en `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (o en tu carpeta SD elegida).
- En la pantalla de registro, pulsa `OK` para pausar/reanudar, `Up`/`Down` para recorrer el historial y `Back` para detener y decidir si conservar el archivo.

## Notas del paquete

Registra datos UART (USART/LPUART) en `apps_data` en texto o hexadecimal.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/2p4g0/flipper-uart-logger)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
