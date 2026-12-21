---
title: "SPI Mem Manager"
description: "Aplicación para leer y escribir chips de memoria SPI de la serie 25."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Aplicación para leer y escribir chips de memoria SPI de la serie 25.

![Captura de pantalla de SPI Mem Manager en Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Oficial (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## Cómo usarla

- Abre `Apps → GPIO → Programmers → SPI Mem Manager` y consulta `Wiring` para conectar un chip flash de la serie 25 por SPI (`A7`/`A6`/`B3`/`A4`).
- Ejecuta `Read` para guardar volcados `.bin` en `/ext/spimem`, o selecciona `Erase` para borrar el chip.
- Abre `Saved` para usar `Write`, `Compare`, ver `Info` o `Delete` sobre los archivos `.bin` guardados.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/spi_mem_manager)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
