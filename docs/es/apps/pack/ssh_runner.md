---
title: "SSH Runner"
description: "Ejecuta comandos SSH y scripts de la tarjeta SD a través de una placa adicional ESP32-S3 + W5500 (LAN/WiFi)."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Ejecuta comandos SSH y scripts de la tarjeta SD a través de una placa adicional ESP32-S3 + W5500 (LAN/WiFi).

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Autor** | SeanChangX |
| **Versión** | `0.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta una placa adicional ESP32-S3 + W5500 (LAN/Wi-Fi) por UART (`TX` 13 / `RX` 14).
- Abre `Apps → GPIO → ESP32 → SSH Runner`, configura `Transport`, `Protocol`, `Auth` y `Host Key` / `Trusted Keys`, y luego selecciona `Connect`.
- Guarda perfiles `.conf` de servidores y scripts en la tarjeta SD en `/ext/apps_data/ssh_runner`, o ejecuta `Link Test 1 MiB` para medir el rendimiento.

## Notas del paquete

Cliente SSH por LAN o WiFi de 2.4 GHz mediante una placa adicional ESP32-S3 + W5500: hosts guardados, autenticación por clave o contraseña, fijado de clave de host y scripts en tarjeta SD.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://scx.tw/links)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
