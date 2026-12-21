---
title: "POCSAG Pager"
description: "Recibe y transmite mensajes POCSAG 512/1200/2400 en las frecuencias compatibles con CC1101."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Recibe y transmite mensajes POCSAG 512/1200/2400 en las frecuencias compatibles con CC1101.

![Captura de pantalla de POCSAG Pager en Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Autor** | @xMasterX & @Shmuma |
| **Versión** | `2.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/pocsag_pager) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → POCSAG Pager` para decodificar POCSAG a `512`/`1200`/`2400` baudios (2FSK, desv. 9.5 kHz; DAPNET por defecto `439.9875 MHz`) o ajustar `Frequency` y `Hopping` (CC1101 interno o externo).
- Para transmitir, configura `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity` y `Text`, y selecciona `>> Send Message <<`.
- Guarda o recupera preajustes `.txt` en `/ext/apps_data/pocsag_pager/presets` mediante `Presets (SD)` y `[+] Save Current`.
- Añade frecuencias RX personalizadas creando `/ext/pocsag/settings.txt` con líneas sin comentar de 9 dígitos como `Frequency: 433000000` (se añaden al final del selector de frecuencias).

## Notas del paquete

Decodificador mejorado por htotoo.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xMasterX/flipper-pager)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/pocsag_pager)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
