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

- Abre `Apps → USB → USB I2S Audio` y consulta `Wiring` para conectar un DAC I2S externo (y MCLK opcional) al cabezal GPIO.
- Configura `Clock` y `Settings`, y luego conecta el Flipper a un equipo por USB para transmitir audio de 16 bits/96 kHz o 24 bits/48 kHz.
- Supervisa la frecuencia de muestreo activa, el volumen del equipo y el estado de silencio desde la vista `Status`.

## Notas del paquete

Tarjeta de sonido USB Audio Class 1 hacia un DAC I2S en el conector GPIO: estéreo de 16 bits hasta 96 kHz / 24 bits hasta 48 kHz, reloj asíncrono con volumen y silencio del host, MCLK seleccionable y guía de cableado integrada.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/xMasterX/flipper_i2s)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
