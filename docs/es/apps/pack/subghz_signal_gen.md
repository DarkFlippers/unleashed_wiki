---
title: "SubGHz Signal Generator"
description: "Generador de señales Sub-GHz para Flipper Zero."
pack: extra
category: "Sub-GHz"
appid: "subghz_signal_gen"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator"]
---
# SubGHz Signal Generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_signal_gen.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Generador de señales Sub-GHz para Flipper Zero.

![Captura de pantalla de SubGHz Signal Generator en Flipper Zero](/pack/screens/subghz_signal_gen.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/subghz_signal_gen.fap` |
| **Autor** | @RocketGod-git |
| **Versión** | `0.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator" target="_blank" rel="noopener">documentación original</a>.</p>

- Si usas un módulo CC1101 externo (admite `5V` en `pin 1`), conéctalo al cabezal GPIO antes de abrir la app.
- Abre `Apps → Sub-GHz → SubGHz Signal Generator` y selecciona una frecuencia en `300–348 MHz`, `387–464 MHz` o `779–928 MHz`.
- Pulsa `Left`/`Right` para moverte entre los dígitos de frecuencia y `Up`/`Down` para ajustar el dígito seleccionado (los valores fuera de banda se autocorrigen).
- Elige un modo de modulación/patrón (como portadora continua OOK 650 kHz) e inicia o detiene la transmisión en pantalla.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
