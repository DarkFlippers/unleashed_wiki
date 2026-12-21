---
title: "CAN Commander"
description: "Kit de diagnóstico y análisis de bus CAN para módulos externos MCP2515/CAN: captura tramas, envía mensajes e inspecciona el tráfico del bus."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Kit de diagnóstico y análisis de bus CAN para módulos externos MCP2515/CAN: captura tramas, envía mensajes e inspecciona el tráfico del bus.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/can_commander.fap` |
| **Autor** | MatthewKuKanich |
| **Versión** | `2.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa ESP32 CAN Commander (Rabbit Labs doble bus, o ESP32-S3 DIY + `SN65HVD230` para `CAN0` y opcional `MCP2517FD`/`MCP2518FD`/`MCP2515` para `CAN1`) por UART (`TX` 13 / `RX` 14) y `5V` (pin 1).
- Abre `Apps → GPIO → CAN Commander` para configurar buses y filtros `CAN0`/`CAN1`, ver paneles en vivo, enviar peticiones OBD-II o reproducir/inyectar tramas CAN (una herramienta activa a la vez).
- Guarda ajustes `.cfg`, perfiles de decodificación DBC (`.dbcprof`) y perfiles de inyección inteligente (`.injprof`) en `/ext/apps_data/can_commander/`.
- El firmware ESP32 también expone las mismas herramientas por serie USB o por una CLI TCP Wi-Fi opcional (desactivada por defecto).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/MatthewKuKanich/CAN_Commander)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
