---
title: "[J305] Geiger Counter"
description: "Funciona con un tubo Geiger J305 en una placa externa."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Funciona con un tubo Geiger J305 en una placa externa.

![Captura de pantalla de [J305] Geiger Counter en Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Autor** | @nmrr |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Cómo usarla

- Conecta una placa externa de contador Geiger J305 a `5V` (pin 1), `GND` y la entrada de pulsos `A7` (pin 2).
- Abre `Apps → GPIO → Sensors → [J305] Geiger Counter` para ver conteos en vivo; los registros con marca temporal se guardan como `/ext/geiger-*.csv`.

## Notas del paquete

¡Funciona con módulo externo!

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/nmrr/flipperzero-geigercounter)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
