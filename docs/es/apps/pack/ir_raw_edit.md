---
title: "IR RAW Edit"
description: "Abre una señal infrarroja .ir, visualiza su forma de onda, elige el inicio y el final con las flechas y guarda solo el tramo recortado como señal RAW."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Abre una señal infrarroja .ir, visualiza su forma de onda, elige el inicio y el final con las flechas y guarda solo el tramo recortado como señal RAW.

![Captura de pantalla de IR RAW Edit en Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Autor** | Lechnio |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/ir_raw_edit) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → IR RAW Edit` y elige `Select .ir file` desde `/ext/infrared` o `Merge .ir signals` (solo análisis/edición; nunca transmite IR).
- Localiza automáticamente la trama limpia más larga con marcadores `A`/`B`, pasando de vista de envolvente (densidad de flancos) a onda cuadrada real al acercar por debajo de ~`40 ms`, con barra superior de resumen.
- Mantén `OK` para abrir el menú de acciones y usar `Save` para guardar el tramo A..B como nuevo `.ir`, `Decode` para decodificar tramas con el firmware, recortar segmentos intermedios o deshacer.
- Configura `Normalize jitter`, `Merge gap` y `Repeat` en `Config`, o combina botones de varios archivos `.ir` en una sola señal RAW reproducible.

## Notas del paquete

Recorta, corta, deshace y combina señales .ir guardadas, normaliza el jitter, decodifica la selección y la guarda como RAW o analizada.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Lechnio/IR-RAW-Edit)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ir_raw_edit)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
