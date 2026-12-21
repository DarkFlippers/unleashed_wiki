---
title: "HID File Transfer"
description: "Consigue la aplicación cliente en el repositorio original."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Consigue la aplicación cliente en el repositorio original.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/hidtransfer.fap` |
| **Autor** | Kavakuo |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">documentación original</a>.</p>

- Transfiere archivos por USB HID (~260 KB/s en 6 endpoints) sin acceso a almacenamiento masivo USB; requiere Windows (PowerShell, sin privilegios) o Linux (requiere root).
- Etapa 1: abre un editor de texto en el host, ejecuta el payload BadUSB `HIDMinimalClient` (~3 min), guarda y ejecuta el script PowerShell/Bash resultante, y extrae y ejecuta el `.zip` creado.
- Etapa 2: abre `Apps → USB → HID File Transfer`, elige `Send Client` para enviar `HIDFullClient.zip`/`HIDFullClient.exe.zip` (~60 KB/s) y ejecuta `HIDFullClient` en el PC.
- Usa `Send File` o `Receive File` (o `Debug Send`/`Debug Receive`) para intercambiar archivos con el equipo.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Kavakuo/HID-File-Transfer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
