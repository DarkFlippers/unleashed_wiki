---
title: "Frequency Analyzer"
description: "Analizador de frecuencias Sub-GHz extraído del firmware Unleashed con soporte para módulos CC1101 externos."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Analizador de frecuencias Sub-GHz extraído del firmware Unleashed con soporte para módulos CC1101 externos.

![Captura de pantalla de Frequency Analyzer en Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Analyzers` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Autor** | bolknote |
| **Versión** | `1.3` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/hangman) |

## Cómo usarla

- Abre `Apps → Sub-GHz → Analyzers → Frequency Analyzer` y activa un transmisor Sub-GHz cercano para medir su frecuencia y nivel de señal.
- Opcionalmente conecta un CC1101 externo por `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` y `5V GPIO (pin 1)`; las listas personalizadas se cargan desde `/ext/subghz/assets/setting_user`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
