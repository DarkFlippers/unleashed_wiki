---
title: "SaFlip"
description: "Herramienta SaFlip de hostelería para Flipper Zero."
pack: extra
category: "NFC"
appid: "saflip"
lastUpdated: false
original: ["https://github.com/aaronjamt/saflip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip"]
---
# SaFlip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/saflip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Herramienta SaFlip de hostelería para Flipper Zero.

![Captura de pantalla de SaFlip en Flipper Zero](/pack/screens/saflip.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Subcarpeta** | `Access` |
| **Ruta en SD** | `/ext/apps/NFC/Access/saflip.fap` |
| **Autor** | Aaronjamt |
| **Versión** | `0.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/aaronjamt/saflip" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → Access → SaFlip` para trabajar con credenciales y cerraduras MIFARE Classic (MFC) Saflok (`Read Card`, `Create` o archivos `.nfc` en `Saved`).
- Inspecciona o modifica datos Basic Access, claves variables, UID (`Edit`, `Change UID`, `Info`) o lee registros de cerradura/tarjeta en tiempo real.
- Usa `Emulate`, `Write`, `Save` o `Save as NFC` (en `/ext/nfc`); ten en cuenta que `Write` formatea automáticamente según la tarjeta presentada (ignorando el tipo elegido en `Edit`/`Create`) y `Optional Function` de clave variable no está probada.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/aaronjamt/saflip)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
