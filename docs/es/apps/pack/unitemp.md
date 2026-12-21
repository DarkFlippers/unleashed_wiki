---
title: "Temp sensors reader"
description: "Lector universal de sensores de temperatura."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lector universal de sensores de temperatura.

![Captura de pantalla de Temp sensors reader en Flipper Zero](/pack/screens/unitemp.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Autor** | Quenon |
| **Versión** | `2.2` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/unitemp) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta sensores a `3V3` (`pin 9`) y `GND` (`8`/`11`/`18`): `Data` Single/1-Wire a GPIO (preferiblemente `pin 17` `1W`); SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` GPIO; o I2C.
- Abre `Apps → GPIO → Sensors → Temp sensors reader`, elige `Add a new sensor`, configura `Model`, `Name` y pin o `I2C address`, y pulsa `Save`.
- Lee en vivo temperatura, humedad, presión, CO2, sensación térmica, punto de rocío e indicadores de calidad ambiental.
- Cambia las unidades (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) en `Settings`; los sensores guardados se almacenan en `/ext/unitemp/sensors.cfg`.

## Notas del paquete

DHT11/22, DS18B20, BMP280, HTU21x y más.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/quen0n/unitemp-flipperzero)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
