---
title: "Logic Analyzer"
description: "Usa el Flipper como analizador lógico Openbench Logic Sniffer (ols) en PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Usa el Flipper como analizador lógico Openbench Logic Sniffer (ols) en PulseView.

![Captura de pantalla de Logic Analyzer en Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Autor** | @g3gg0 |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta hasta 8 canales digitales (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) y conecta el Flipper al PC por USB.
- Abre `Apps → GPIO → Testers → Logic Analyzer` y añade un dispositivo `Openbench Logic Sniffer (ols)` en PulseView usando el segundo puerto serie del Flipper (o ejecuta `pulseview -d ols:conn=/dev/ttyACM1`).
- Arma una captura única (hasta `16,384` muestras, rango ~100 kHz; cualquier disparador definido se activa al cambiar la señal) y cierra/reabre la ventana de captura de PulseView entre ejecuciones.

## Notas del paquete

Cómo usar.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/g3gg0/flipper-logic_analyzer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
