---
title: "USB I2S Audio"
description: "Tarjeta de sonido USB Audio Class 1: estéreo de 16 bits hasta 96 kHz / 24 bits hasta 48 kHz, I2S (SAI1) en el conector GPIO, MCLK opcional."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Tarjeta de sonido USB Audio Class 1: estéreo de 16 bits hasta 96 kHz / 24 bits hasta 48 kHz, I2S (SAI1) en el conector GPIO, MCLK opcional.

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/usb_i2s.fap` |
| **Autor** | xMasterX(MMX) |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un DAC Philips I2S de 3.3V: `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- Para el reloj `Internal` por defecto (sin MCLK): conecta `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) o `MAX98357A` (`SD`→`VIN`); `TDA1541A` requiere modo de 16 bits y alimentación externa.
- Abre `Apps → USB → USB I2S Audio`, configura `Clock` (`Internal`, salida MCLK u oscilador externo) y `Settings`, y conecta por USB (UAC1 sin controladores).
- Transmite estéreo de 16 bits (`32–96 kHz`) o 24 bits (`32–48 kHz`); revisa `Status` para frecuencia de muestreo, llenado de búfer, cortes, volumen/silencio del host y medidores L/R.

## Notas del paquete

Tarjeta de sonido USB Audio Class 1 hacia un DAC I2S en el conector GPIO: estéreo de 16 bits hasta 96 kHz / 24 bits hasta 48 kHz, reloj asíncrono con volumen y silencio del host, MCLK seleccionable y guía de cableado integrada.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xMasterX/flipper_i2s)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
