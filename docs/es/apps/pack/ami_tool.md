---
title: "AmiTool"
description: "Kit de herramientas NTAG215 para Flipper Zero orientado a etiquetas usadas con consolas de videojuegos."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

Kit de herramientas NTAG215 para Flipper Zero orientado a etiquetas usadas con consolas de videojuegos.

![Captura de pantalla de AmiTool en Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Subcarpeta** | `Gaming` |
| **Ruta en SD** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Autor** | Firefox2100 |
| **Versión** | `0.3.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → Gaming → AmiTool` y elige `Read`, `Generate` (`Select by Name` o `Select by Games`) o `Blank Tag Emulation`.
- Coloca tu propio `key_retail.bin` en `/ext/apps_data/ami_tool` para habilitar la generación de personajes y la aleatorización de `Change UID` (no incluido).
- Con una etiqueta cargada, elige `Emulate`, `Write to Tag` (`NTAG215` en blanco), `Change UID`, `Usage Info` o `Save to Storage` como `.nfc`; las etiquetas generadas empiezan vacías sin datos de propietario ni juego.
- Mantén la parte trasera del Flipper apoyada en el lector de la consola o en la etiqueta física mientras emulas o escribes, y haz copia de seguridad de etiquetas importantes antes.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Firefox2100/ami-tool)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
