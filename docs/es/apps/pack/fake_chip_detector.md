---
title: "Fake Chip Detector"
description: "Comprueba si un sensor I2C es realmente el chip que te vendieron antes de soldarlo."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Comprueba si un sensor I2C es realmente el chip que te vendieron antes de soldarlo.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Autor** | hleserg |
| **Versión** | `0.13` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta tu sensor I2C (masa primero, solo 3.3V): pin 8 → GND, pin 9 → 3V3, pin 15 → SDA, pin 16 → SCL.
- Abre `Apps → GPIO → Programmers → Fake Chip Detector` y selecciona `Scan I2C bus` o `Scan 1-Wire` (consulta `How to wire` como guía).
- Usa `Live tests`, `UART self-test` y `Settings` para configurar la velocidad de sondeo, notificaciones y el registro automático.

## Notas del paquete

Lee el registro de ID de fábrica de un sensor I2C para determinar si realmente es el chip que te vendieron.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/hleserg/flipper-fake-chip-detector)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
