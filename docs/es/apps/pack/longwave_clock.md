---
title: "Longwave Clock"
description: "Decodifica o demuestra señales horarias de onda larga."
pack: extra
category: "GPIO"
appid: "longwave_clock"
lastUpdated: false
original: ["https://github.com/flipper_longwave_clock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock"]
---
# Longwave Clock

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/longwave_clock.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Decodifica o demuestra señales horarias de onda larga.

![Captura de pantalla de Longwave Clock en Flipper Zero](/pack/screens/longwave_clock.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/longwave_clock.fap` |
| **Autor** | @m7i-org |
| **Versión** | `0.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/longwave_clock) |

## Cómo usarla

- Conecta la salida de un receptor de señal horaria de onda larga a un pin de datos GPIO configurable (`A4`, `A7`, `B2`, `C0` o `C1`).
- Abre `Apps → GPIO → Longwave Clock` y configura `Data pin`, `GPIO data` y `Run mode` para decodificar o demostrar señales.
- Las configuraciones DCF77 y MSF se guardan en `/ext/apps_data/longwave_clock/`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/flipper_longwave_clock)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/longwave_clock)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
