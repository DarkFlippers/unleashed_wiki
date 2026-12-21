---
title: "Wii EC Analyser"
description: "Aplicación para probar mandos de extensión de Wii."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Aplicación para probar mandos de extensión de Wii.

![Captura de pantalla de Wii EC Analyser en Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Autor** | @csBlueChip |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un mando Wii Extension Controller (mediante WiiChuck/Nunchucky) al I2C del Flipper: `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Advertencia: los adaptadores WiiChuck/Nunchucky carecen de polarización; verifica dos veces la orientación de los pines antes de conectar para evitar tensión inversa.
- Abre `Apps → GPIO → Testers → Wii EC Analyser` (la pantalla inicial desaparece al pulsar cualquier tecla o tras 3.5 s) para probar y calibrar Nunchucks y Classic Controllers oficiales.
- Solo funcionan mandos compatibles con inicialización sin cifrado; en la pantalla de espera, pulsa `Left` para la pantalla inicial o `Back` para salir.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
