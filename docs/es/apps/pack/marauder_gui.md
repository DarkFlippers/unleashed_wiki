---
title: "Marauder GUI"
description: "Aplicación complementaria para ESP32 Marauder: ataques WiFi/BT, detectores y herramientas de red por UART."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Aplicación complementaria para ESP32 Marauder: ataques WiFi/BT, detectores y herramientas de red por UART.

![Captura de pantalla de Marauder GUI en Flipper Zero](/pack/screens/marauder_gui.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Autor** | mel4mi |
| **Versión** | `1.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa ESP32 Marauder al UART del Flipper (`TX` pin 13 → `RX` de Marauder, `RX` pin 14 → `TX` de Marauder, `GND` común; lógica `3.3V` a `115200` baudios, sin conversor de nivel; `5V` pin 1 si alimentas la placa).
- Abre `Apps → GPIO → ESP32 → Marauder GUI` para controlar la CLI serie de Marauder mediante menús del Flipper sin escribir comandos.
- Ejecuta escaneos de AP con `Select APs` multiobjetivo, ataques Wi-Fi (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi Spam, Evil Portal/Karma serie, 7 modos de spam BLE y buscador/suplantador de AirTag.
- Usa 10 detectores en vivo (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, gafas Meta, skimmer BLE, cámara Flock) y el visor `.pcap` integrado; los datos se guardan en `/ext/apps_data/marauder_gui`.

## Notas del paquete

Aplicación por menús para ESP32 Marauder: captura PCAP en tarjeta SD con visor de archivos .pcap guardados, opciones PMKID, GPS, menús de reconocimiento y herramientas.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
