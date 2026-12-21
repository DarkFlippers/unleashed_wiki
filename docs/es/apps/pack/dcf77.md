---
title: "DCF77 Transmitter"
description: "Laboratorio emulador de relojes radiocontrolados con DCF77, MSF, WWVB, JJY y otros, además de numerosas funciones de depuración."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas / Clocks</span>
</div>

Laboratorio emulador de relojes radiocontrolados con DCF77, MSF, WWVB, JJY y otros, además de numerosas funciones de depuración.

![Captura de pantalla de DCF77 Transmitter en Flipper Zero](/pack/screens/dcf77.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Clocks` |
| **Ruta en SD** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Autor** | @arha |
| **Versión** | `2.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/dcf77) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Clocks → DCF77 Transmitter`, elige un protocolo (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` o `HBG`) en `Signal & LF` y pulsa `Start`.
- Usa `Advanced` para `Time warp` (pausar, invertir o escalar minutos por segundo real), `Tx Ratio` (tramas `x/y` para simular mala recepción) o frecuencia LF personalizada (`20–200 kHz`).
- El alcance LF interno a `77.5 kHz` es muy débil; prueba `125 kHz` (frecuencia resonante del Flipper) cerca del reloj, o conecta una varilla de ferrita sintonizada/driver con transistor a la salida RF GPIO.
- Activa salidas `SubGHz` (audible en radio portátil) o `Debug` (banda base/RF GPIO configurable, LED, zumbador); los ajustes se guardan en `/ext/apps_data/dcf77`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/arha/flipper-dcf77)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
