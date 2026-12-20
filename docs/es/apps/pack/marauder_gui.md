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

- Conecta una placa ESP32 flasheada con firmware Marauder por UART (`TX` 13 / `RX` 14) y 5V (pin 1).
- Abre `Apps → GPIO → ESP32 → Marauder GUI` para acceder a ataques Wi-Fi/BT, detectores, PMKID, Recon, GPS y menús de herramientas.
- Guarda capturas `.pcap` en la tarjeta SD e inspecciónalas en el visor `.pcap` integrado; los datos de la app están en `/ext/apps_data/marauder_gui`.

## Notas del paquete

Aplicación por menús para ESP32 Marauder: captura PCAP en tarjeta SD con visor de archivos .pcap guardados, opciones PMKID, GPS, menús de reconocimiento y herramientas.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
