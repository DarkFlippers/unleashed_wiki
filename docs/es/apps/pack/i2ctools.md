---
title: "[GPIO] i2c Tools"
description: "Enlace original. Conjunto de herramientas I2C para Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Enlace original. Conjunto de herramientas I2C para Flipper Zero.

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autor** | @NaejEL |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/i2ctools) |

## Cómo usarla

- Conecta tu objetivo I2C de 3.3V a `C0` (`SCL`, pin 16), `C1` (`SDA`, pin 15) y `GND`; usa un aislador I2C si los niveles de voltaje no son seguros.
- Abre `Apps → GPIO → [GPIO] i2c Tools` para escanear direcciones, rastrear el tráfico del bus o inspeccionar los dispositivos I2C conectados.

## Notas del paquete

C0 -> SCL / C1 -> SDA / GND -> GND.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/NaejEL/flipperzero-i2ctools)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
