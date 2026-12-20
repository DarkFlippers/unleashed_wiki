---
title: "BadUSB MSC"
description: "Scripts BadUSB y unidad aislada de almacenamiento masivo USB."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Scripts BadUSB y unidad aislada de almacenamiento masivo USB.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/badusb_msc.fap` |
| **Autor** | ZombieDolphin |
| **Versión** | `0.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Coloca scripts Ducky `.txt` en `/ext/badusb` y abre `Apps → USB → BadUSB MSC` para ejecutar BadUSB junto a una unidad USB de almacenamiento masivo FAT16 aislada.
- Configura `Connection`, `Keyboard Layout (global)` (`.kl`), `Storage Name`, descriptores USB (`Set Manufacturer/Product Name`) u opciones BLE en los ajustes.
- Gestiona archivos en la unidad FAT16 aislada con el gestor de archivos integrado; los datos de la app están en `/ext/apps_data/badusb_msc`.

## Notas del paquete

Dispositivo compuesto USB HID BadUSB + unidad aislada de almacenamiento masivo USB FAT16 con gestor de archivos en el dispositivo. Correcciones de RAM/OOM, estabilidad USB HID/MSC, remontaje FAT16, `assets/layouts` y nombre de almacenamiento configurable por @xMasterX.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
