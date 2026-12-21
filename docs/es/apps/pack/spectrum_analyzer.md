---
title: "Spectrum Analyzer"
description: "Muestra un gráfico de espectrograma para visualizar las señales de RF a tu alrededor."
pack: base
category: "Sub-GHz"
appid: "spectrum_analyzer"
lastUpdated: false
original: ["https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer"]
---
# Spectrum Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spectrum_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Muestra un gráfico de espectrograma para visualizar las señales de RF a tu alrededor.

![Captura de pantalla de Spectrum Analyzer en Flipper Zero](/pack/screens/spectrum_analyzer.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Analyzers` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Analyzers/spectrum_analyzer.fap` |
| **Autor** | @xMasterX & @theY4Kman & @ALEEF02 & @LittleHelper00 (original by @jolcese) |
| **Versión** | `1.6` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/spectrum_analyzer) |

## Cómo usarla

- Abre `Apps → Sub-GHz → Analyzers → Spectrum Analyzer` para graficar en vivo la amplitud de señales Sub-GHz por frecuencia.
- Usa `Left`/`Right` para cambiar de banda, `Up`/`Down` para hacer zoom, `OK` para ajustar el ancho de barrido y mantén pulsado `OK` para alternar entre `DEFAULT` y `NARROW` (58 kHz).
- Consulta ráfagas breves en la etiqueta persistente de pico `Last:`; tus ajustes de vista se guardan automáticamente al salir.

## Notas del paquete

Modo Ultra Narrow y escaneo de canales no consecutivos + muchas mejoras por @ALEEF02 y @LittleHelper00.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/spectrum_analyzer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
