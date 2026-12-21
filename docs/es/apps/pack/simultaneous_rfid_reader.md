---
title: "Simultaneous UHF RFID Reader"
description: "Lector UHF RFID simultáneo compatible con los lectores M6E Nano, M7E Hecto y serie YRM1000. ¡Lee hasta 150 etiquetas UHF por segundo usando lectores ThingMagic!"
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lector UHF RFID simultáneo compatible con los lectores M6E Nano, M7E Hecto y serie YRM1000. ¡Lee hasta 150 etiquetas UHF por segundo usando lectores ThingMagic!

![Captura de pantalla de Simultaneous UHF RFID Reader en Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `UHF` |
| **Ruta en SD** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Autor** | @RileyHaffner |
| **Versión** | `1.1.2` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un lector UHF M6E Nano, M7E Hecto o YRM1000 al UART del Flipper (`TX` pin 13 / `RX` pin 14) y `5V` (`pin 1`).
- Abre `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, ajusta `Configure` y ejecuta `Read` (M6E/M7E leen hasta 150 etiquetas/s y recorren varias etiquetas).
- Inspecciona en desplazamiento los bancos EPC, TID, User y Reserved, o gestiona etiquetas en `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- Las etiquetas guardadas se almacenan en `/ext/apps_data/simultaneous_rfid_reader/`; las escrituras en TID fallan en etiquetas bloqueadas, y lock/kill están limitados en M6E/M7E.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
