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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autor** | Gl1tchub |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un adaptador externo de tarjeta SD al SPI del Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Abre `Apps → GPIO → SD SPI` y ejecuta `SD Init` o `SD Status` para comprobar la tarjeta conectada.
- Configura `Password` y ejecuta `SD Lock`, `SD Unlock` o `SD Force Erase`; los datos de la app se guardan en `/ext/apps_data/sdspi`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
