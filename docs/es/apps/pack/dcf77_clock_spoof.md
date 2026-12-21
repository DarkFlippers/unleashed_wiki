---
title: "DCF77 Clock Spoof"
description: "Suplanta una señal horaria DCF77 con una hora seleccionable mediante la antena RFID y el pin GPIO A4."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas / Clocks</span>
</div>

Suplanta una señal horaria DCF77 con una hora seleccionable mediante la antena RFID y el pin GPIO A4.

![Captura de pantalla de DCF77 Clock Spoof en Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Clocks` |
| **Ruta en SD** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Autor** | mdaskalov & Molodos |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Clocks → DCF77 Clock Spoof`; coloca un reloj DCF77 a menos de `50 cm` de la antena RFID (sincroniza en 2–5 min) o usa PWM de `77.5 kHz` en GPIO `A4` (pin 4).
- Controles por defecto: `OK` alterna el parpadeo LED, `Up`/`Down` cambia entre `CEST` (horario de verano) y `CET`, y `Left`/`Right` entra en modo edición.
- Controles de edición: `Left`/`Right` elige horas/minutos/segundos, `Up`/`Down` ajusta el valor (avanza la fecha al desbordar), `OK` guarda y `Back` descarta.
- Para la salida en GPIO `A4`, conecta una antena de ferrita con una resistencia de `330 Ω` y un condensador a `GND` (o un pequeño zumbador/auricular); mantén corto alcance para pruebas locales.

## Notas del paquete

fork de dcf77-clock-sync.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/molodos/dcf77-clock-spoof)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
