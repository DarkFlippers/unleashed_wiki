---
title: "Passport Reader"
description: "Lee pasaportes electrónicos y documentos de viaje eMRTD por NFC mediante autenticación BAC."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lee pasaportes electrónicos y documentos de viaje eMRTD por NFC mediante autenticación BAC.

![Captura de pantalla de Passport Reader en Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/passy.fap` |
| **Autor** | bettse |
| **Versión** | `1.6` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/passy) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → Passport Reader` e introduce las credenciales MRZ BAC del pasaporte: número de pasaporte, fecha de nacimiento y fecha de caducidad.
- Apoya la parte trasera del Flipper Zero plana sobre el chip NFC del pasaporte electrónico / eMRTD para autenticar y leer sus datos.
- Activa el modo `Debug` del Flipper para desbloquear el menú oculto `Advanced` e inspeccionar grupos de datos (DG) adicionales.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/bettse/passy)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/passy)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
