---
title: "[SPI] Terminal"
description: "Aplicación de terminal para la interfaz SPI."
pack: extra
category: "GPIO"
appid: "flipper_spi_terminal"
lastUpdated: false
original: ["https://github.com/janwiesemann/flipper-spi-terminal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal"]
---
# [SPI] Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_spi_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Aplicación de terminal para la interfaz SPI.

![Captura de pantalla de [SPI] Terminal en Flipper Zero](/pack/screens/flipper_spi_terminal.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/flipper_spi_terminal.fap` |
| **Autor** | Jan Wiesemann |
| **Versión** | `0.4` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flipper_spi_terminal) |

## Cómo usarla

- Conecta tu dispositivo SPI objetivo al GPIO del Flipper: `A7` (MOSI), `A6` (MISO), `B3` (SCK) y `A4` (CS).
- Abre `Apps → GPIO → [SPI] Terminal` para enviar e inspeccionar tráfico SPI; pulsa `OK` para ver la ayuda en pantalla.
- Los últimos ajustes usados en la terminal se guardan automáticamente en `/ext/apps_data/flipper_spi_terminal`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/janwiesemann/flipper-spi-terminal)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_spi_terminal)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
