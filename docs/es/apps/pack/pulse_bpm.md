---
title: "Pulse BPM"
description: "Pulsa al ritmo del pulso para medir la frecuencia cardíaca; BPM en vivo y bloqueo tras 20 segundos."
pack: extra
category: "Tools"
appid: "pulse_bpm"
lastUpdated: false
original: ["https://github.com/alaviation/flipper-pulse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pulse_bpm"]
---
# Pulse BPM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pulse_bpm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas / Timers</span>
</div>

Pulsa al ritmo del pulso para medir la frecuencia cardíaca; BPM en vivo y bloqueo tras 20 segundos.

![Captura de pantalla de Pulse BPM en Flipper Zero](/pack/screens/pulse_bpm.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Timers` |
| **Ruta en SD** | `/ext/apps/Tools/Timers/pulse_bpm.fap` |
| **Autor** | iz1poz |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/pulse_bpm) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/alaviation/flipper-pulse" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Timers → Pulse BPM`, localiza el pulso en la muñeca o el cuello y pulsa `OK` en el primer latido para iniciar el temporizador de 20 segundos.
- Toca `OK` en cada latido para actualizar los BPM en directo (los toques separados menos de 250 ms se ignoran como antirrebote); la lectura se bloquea automáticamente a los 20 segundos.
- Una vez bloqueada, pulsa `OK` para empezar de nuevo o `Back`/`Left` para salir (solo ayuda de cronometraje, no es un dispositivo médico).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/alaviation/flipper-pulse)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pulse_bpm)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/pulse_bpm)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
