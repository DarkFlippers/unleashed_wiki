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

- Conecta un módulo externo MCP2515/CAN al UART del Flipper (`TX` 13 / `RX` 14) y 5V (pin 1) según sea necesario.
- Abre `Apps → GPIO → CAN Commander` para configurar ajustes y filtros de `CAN0`/`CAN1`, supervisar tráfico o inyectar bytes personalizados.
- Gestiona perfiles `.cfg`, configuraciones DBC y conjuntos de ranuras en `/ext/apps_data/can_commander/`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/MatthewKuKanich/CAN_Commander)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
