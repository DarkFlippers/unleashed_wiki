---
title: "Hotspot Arcade"
description: "Aloja un punto de acceso de juegos multijugador sin conexión en una placa WiFi ESP32 (placa de desarrollo oficial S2, WROOM o C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Aloja un punto de acceso de juegos multijugador sin conexión en una placa WiFi ESP32 (placa de desarrollo oficial S2, WROOM o C5).

![Captura de pantalla de Hotspot Arcade en Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Autor** | Tarik Caramanico |
| **Versión** | `1.10.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/hotspot_arcade) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa ESP32 compatible (WiFi Dev Board oficial `ESP32-S2`, `ESP32 WROOM` o `ESP32-C5`) por UART (`TX` 13 / `RX` 14) y `5V` (pin 1).
- Abre `Apps → GPIO → ESP32 → Hotspot Arcade`, elige tu modelo de placa e inicia el punto de acceso Wi-Fi abierto; los móviles cercanos se unen mediante portal cautivo en su navegador sin internet ni instalar apps.
- El Flipper gestiona la sala y el marcador mientras el ESP32 aloja 20 juegos controlados desde el móvil (`Trivia` desde paquetes en SD, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) con avatares emoji y reacciones.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/tarikbc/hotspot-arcade)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/hotspot_arcade)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
