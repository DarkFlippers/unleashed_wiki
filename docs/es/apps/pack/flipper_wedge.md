---
title: "Flipper Wedge"
description: "Lee etiquetas RFID/NFC y escribe sus UIDs como teclado HID por USB o Bluetooth. Admite 5 modos de escaneo y registros de texto NDEF."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Lee etiquetas RFID/NFC y escribe sus UIDs como teclado HID por USB o Bluetooth. Admite 5 modos de escaneo y registros de texto NDEF.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Autor** | Dangerous Things |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flipper_wedge) |

## Cómo usarla

- Abre `Apps → Tools → Flipper Wedge`, entra en `Settings` y elige `Output:` (USB o Bluetooth mediante `Pair Bluetooth...`) más `KB Layout:`.
- Selecciona uno de los 5 modos de escaneo (`Start Mode:`) y acerca una etiqueta NFC o RFID para escribir su UID o registro de texto NDEF como entrada de teclado HID.
- Ajusta `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:` y `Log to SD:` (los registros se guardan en `/ext/apps_data/flipper_wedge/scan_log.txt`; las distribuciones en `layouts/`).

## Notas del paquete

Lee etiquetas NFC/RFID y escribe sus UIDs como teclado HID por USB o Bluetooth.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/DangerousThings/flipper-wedge)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
