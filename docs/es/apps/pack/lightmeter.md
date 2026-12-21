---
title: "Lightmeter"
description: "Aplicación de fotómetro para fotografía."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Aplicación de fotómetro para fotografía.

![Captura de pantalla de Lightmeter en Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Autor** | Oleksii Kutuzov |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/lightmeter) |

## Cómo usarla

- Conecta un sensor de luz I2C BH1750 o MAX44009 a `3.3V`, `GND`, `C0` (`SCL`) y `C1` (`SDA`) (verifícalo en `Help and Pinout`).
- Abre `Apps → GPIO → Sensors → Lightmeter` y selecciona tu `Sensor`, `I2C address` y `Resolution`.
- Ajusta `ISO`, `ND factor` y `Diffusion dome` para lecturas de exposición, o activa `Lux meter only` para ver la salida en lux sin procesar.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/lightmeter)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
