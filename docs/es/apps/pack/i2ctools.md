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

![Captura de pantalla de [GPIO] i2c Tools en Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autor** | @NaejEL |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/i2ctools) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta tu objetivo I2C de `3.3V` a `C0` (`SCL`, pin 16), `C1` (`SDA`, pin 15) y `GND`; usa un aislador I2C como `ISO1541` si el voltaje lógico del objetivo es incierto.
- Abre `Apps → GPIO → [GPIO] i2c Tools` para ejecutar `Scanner` (encontrar direcciones de periféricos), `Sender` (enviar comandos y leer respuestas) o rastrear tráfico del bus.

## Notas del paquete

C0 -> SCL / C1 -> SDA / GND -> GND.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/NaejEL/flipperzero-i2ctools)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
