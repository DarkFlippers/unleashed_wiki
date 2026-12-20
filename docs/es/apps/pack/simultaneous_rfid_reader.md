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

- Conecta un lector UHF ThingMagic M6E Nano, M7E Hecto o YRM1000 al UART del Flipper (`TX` 13 / `RX` 14) y 5V (pin 1).
- Abre `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, ajusta las opciones en `Configure` y selecciona `Read` para inventariar etiquetas.
- Usa `Saved` para ver `Tag Data`, `Write`, `Lock`, `Kill`, `Rename` o `Delete` sobre etiquetas; los EPC guardados se almacenan en `/ext/apps_data/simultaneous_rfid_reader/`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
