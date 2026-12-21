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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/nmrr/flipperzero-geigercounter" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa externa de contador Geiger J305 a `5V` (pin 1), `GND` y entrada de pulsos `A7` (pin 2); puentea `A4` con `A7` para probar la app sin placa Geiger.
- Abre `Apps → GPIO → Sensors → [J305] Geiger Counter` para ver conteos en vivo, gráficos autoescalados y varios niveles de zoom; los registros fechados se guardan como `/ext/geiger-*.csv`.
- El tubo J305 detecta solo rayos beta y gamma (no alfa); las lecturas en `Sv`/`Rad` usan un factor de conversión gamma de `0.0081` y son aproximadas.

## Notas del paquete

¡Funciona con módulo externo!

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/nmrr/flipperzero-geigercounter)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
