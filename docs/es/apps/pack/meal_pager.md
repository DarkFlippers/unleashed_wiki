---
title: "Restaurant Pager Trigger"
description: "Activa avisadores de restaurante por fuerza bruta, útil para comprobar si siguen funcionando."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Activa avisadores de restaurante por fuerza bruta, útil para comprobar si siguen funcionando.

![Captura de pantalla de Restaurant Pager Trigger en Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Autor** | leedave |
| **Versión** | `1.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Restaurant Pager Trigger`; en `Settings`, elige `Pager Type:`, `Signal Repeat` (`1`–`10`; `0` no envía nada), `First/Last Station` (≤10 rec.) y `First/Last Pager` (`0`–`31` habitual).
- Elige `Send Data` para transmitir avisos en todo el rango (admite `5V` GPIO pin 1 para placas RF externas); LED amarillo parpadeando = generando códigos, LED morado parpadeando = transmitiendo.
- Mantén pequeños los rangos de estación/buscapersonas para que las señales generadas no agoten la RAM; los datos y archivos `.sub` se guardan en `/ext/apps_data/meal_pager` y `/ext/subghz`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/leedave/flipper-zero-meal-pager)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
