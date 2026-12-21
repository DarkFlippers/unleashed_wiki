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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo ESP32-S3 + W5500 (o Waveshare ESP32-S3-ETH) con firmware SSH Runner por UART (`TX` pin 13 / `RX` pin 14).
- Abre `Apps → GPIO → ESP32 → SSH Runner` y configura Ethernet o Wi-Fi 2.4 GHz (`Transport`, DHCP/estática), `Auth` y fijación de `Host Key` (`prompt`/`strict`/`off`).
- Autentica con contraseña o claves Ed25519/ECDSA/RSA (generadas en el dispositivo o desde SD) y ejecuta comandos cortos, guardados o scripts en SD.
- Guarda perfiles de host `.conf` y scripts en `/ext/apps_data/ssh_runner` (o edítalos con la utilidad USB `sshrunner`); ejecuta `Link Test 1 MiB` para medir rendimiento.

## Notas del paquete

Cliente SSH por LAN o WiFi de 2.4 GHz mediante una placa adicional ESP32-S3 + W5500: hosts guardados, autenticación por clave o contraseña, fijado de clave de host y scripts en tarjeta SD.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://scx.tw/links)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
