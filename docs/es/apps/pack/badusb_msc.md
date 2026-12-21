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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">documentación original</a>.</p>

- Coloca payloads DuckyScript `.txt` en `/ext/badusb` y abre `Apps → USB → BadUSB MSC` para ejecutar un teclado HID junto con un disco virtual FAT16 persistente de 8 MiB (`drive.img`, etiquetado `BADUSBMSC` en Windows).
- Usa `BadUSB` para elegir un script y configurar la distribución de teclado (55 distribuciones `.kl` se autoinstalan sin sobrescribir las personalizadas), identidad USB o transporte USB/BLE HID (la unidad MSC es solo USB).
- Usa `Files` para explorar y gestionar archivos locales en el volumen FAT16 aislado; los datos de la app residen en `/ext/apps_data/badusb_msc`.
- Expulsa de forma segura `BADUSBMSC` en el equipo antes de cerrar la app o desconectar el USB para evitar corrupción del disco virtual.

## Notas del paquete

Dispositivo compuesto USB HID BadUSB + unidad aislada de almacenamiento masivo USB FAT16 con gestor de archivos en el dispositivo. Correcciones de RAM/OOM, estabilidad USB HID/MSC, remontaje FAT16, `assets/layouts` y nombre de almacenamiento configurable por @xMasterX.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
