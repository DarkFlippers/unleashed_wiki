---
title: "IR Remote"
description: "Asigna cualquier botón de un mando IR a los botones de la cruceta del Flipper, ofreciendo otra forma de usarlo como mando a distancia."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Asigna cualquier botón de un mando IR a los botones de la cruceta del Flipper, ofreciendo otra forma de usarlo como mando a distancia.

![Captura de pantalla de IR Remote en Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/ir_remote.fap` |
| **Autor** | @Hong5489 & @friebel & @d4ve10 |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">documentación original</a>.</p>

- Coloca mapeos `.txt` en `/ext/infrared/remote` (o `/ext/ir_remote`): `REMOTE: /ext/infrared/<file>.ir` con nombres de señal corta (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) y larga (`UPHOLD`..`OKHOLD`).
- Añade `REPEATSIGNAL: false` para desactivar la repetición al mantener pulsado, separa hasta 11 mandos en un mismo archivo con líneas en blanco y selecciona opcionalmente IR interno o externo (admite `5V` pin 1).
- Abre `Apps → Infrared → IR Remote`, elige un archivo `.txt`, pulsa o mantén botones para transmitir y mantén `Back` para salir.

## Notas del paquete

Mejoras por friebel: opción de mantener pulsado y soporte RAW por d4ve10.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Hong5489/ir_remote)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
