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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Flipper Wedge`, entra en `Settings` y elige `Output:` (USB HID, Bluetooth mediante `Pair Bluetooth...` o salida dual simultánea) junto con `KB Layout:` internacional (desde `layouts/`).
- Elige una de las 5 opciones de `Start Mode:` (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID` o `RFID + NFC`) y acerca una etiqueta para escribir su UID o registro de texto NDEF.
- Admite RFID `125 kHz` (EM4100, HID Prox, Indala) y NFC `13.56 MHz` (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Type 2/4/5).
- Configura `Byte Delimiter:` (espacio, dos puntos, guion, ninguno), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), nivel de vibración y `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Notas del paquete

Lee etiquetas NFC/RFID y escribe sus UIDs como teclado HID por USB o Bluetooth.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/DangerousThings/flipper-wedge)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
