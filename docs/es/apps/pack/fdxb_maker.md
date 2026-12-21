---
title: "FDX-B Maker"
description: "Creador de archivos en formato FDX-B para microchips de animales."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Creador de archivos en formato FDX-B para microchips de animales.

![Captura de pantalla de FDX-B Maker en Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | RFID |
| **Ruta en SD** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Autor** | Skye Gibbs |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/fdxb_maker) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → RFID → FDX-B Maker` y elige `New` o `Edit` para crear o actualizar archivos `.rfid` FDX-B conformes a ISO en `/ext/lfrfid` (listos para escribir en chips `T5577` o `EM4305`).
- Ajusta `Country Code` (`0`–`999` ISO 3166; `900`–`998` fabricante, `999` prueba; `1000`–`1023` no estándar) y `National Identification Code` de 12 dígitos (`0`–`274877906943`).
- Configura `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`) y `RUDI bit` (déjalo en `No` para FDX-B estándar).
- Usa `Data block` de 3 bytes para bytes personalizados, `Off` o modo `Temp` para codificar temperaturas de `74°F` a `125°F`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/snowsign/fdxb-maker)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/fdxb_maker)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
