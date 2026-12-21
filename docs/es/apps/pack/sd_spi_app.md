---
title: "SD SPI"
description: "Gestión de bloqueo SPI de tarjetas SD."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Gestión de bloqueo SPI de tarjetas SD.

![Captura de pantalla de SD SPI en Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autor** | Gl1tchub |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un lector SD externo al SPI del Flipper: `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Abre `Apps → GPIO → SD SPI` y ejecuta `SD Init` cada vez que conectes una tarjeta; verifica que `R1` muestre `NO ERROR` en `SD Status` antes de ejecutar comandos CMD42.
- Fija `Password` y ejecuta `SD Lock` o `SD Unlock`; `SD Force Erase` elimina una contraseña desconocida pero borra permanentemente todos los datos de la tarjeta.
- Tras el primer guardado, la contraseña se almacena en `/ext/apps_data/sdspi/pwd.txt`, que puede editarse externamente para usar caracteres no disponibles en el teclado del Flipper.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
