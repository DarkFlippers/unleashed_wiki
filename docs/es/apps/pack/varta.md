---
title: "Varta"
description: "Aplicación para trabajar con llaves y lectores Varta-M."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Aplicación para trabajar con llaves y lectores Varta-M.

![Captura de pantalla de Varta en Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | RFID |
| **Ruta en SD** | `/ext/apps/RFID/varta.fap` |
| **Autor** | mishamyte |
| **Versión** | `1.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → RFID → Varta` y selecciona `Read` con un llavero Varta-M (`АКД-2020М`) en la parte trasera del Flipper para comprobar su ID y marcador anticopia oculto.
- La lectura informa `Genuine key`, `Unprotected clone` (copia EM4100 simple que no abrirá puertas), `Not a Varta key` o `Not an EM4100`.
- Usa `Add Manually` para reconstruir una llave completa funcional usando solo el número de ID impreso en un llavero.
- Ejecuta `Emulate` para abrir porteros compatibles, `Info` para inspeccionar campos o `Save T5577 Dump` para guardar un volcado `.rfid` en `/ext/lfrfid`.

## Notas del paquete

Lee, identifica y emula llaves de portero automático Варта-М (Varta-M), reconstruye una llave funcional a partir del número impreso en el llavero y comprueba qué solicita un lector.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/varta)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
