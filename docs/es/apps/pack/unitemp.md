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

- Conecta un sensor digital compatible (DHT11/22, DS18B20, BMP280, HTU21x, etc.) por I2C, SPI, 1-Wire o un pin GPIO configurable.
- Abre `Apps → GPIO → Sensors → Temp sensors reader`, elige `Add a new sensor`, configura `Model`, `Name` y pin o `I2C address`, y pulsa `Save`.
- Cambia las unidades de temperatura y presión en `Settings`; las definiciones de sensores se guardan en `/ext/unitemp/sensors.cfg`.

## Notas del paquete

DHT11/22, DS18B20, BMP280, HTU21x y más.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/quen0n/unitemp-flipperzero)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
