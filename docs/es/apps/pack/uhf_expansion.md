---
title: "UHF Expansion"
description: "Lector de inventario UHF RFID por GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lector de inventario UHF RFID por GPIO UART.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `UHF` |
| **Ruta en SD** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Autor** | MTools Tec |
| **Versión** | `1.9` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/uhf_expansion) |

## Cómo usarla

- Conecta una placa de expansión UHF MTools al UART del Flipper (`TX` 13 / `RX` 14) más los pines de control `A7` (pin 2) y `C0` (pin 16).
- Abre `Apps → GPIO → UHF → UHF Expansion` para ejecutar inventarios, filtrar EPC, leer/escribir memoria de etiquetas y configurar regiones (FCC, ETSI, CHN o personalizada).
- Las bibliotecas de etiquetas guardadas se almacenan en `/ext/apps_data/uhf_expansion/`.

## Notas del paquete

Inventario UHF RFID, lectura/escritura de memoria de etiquetas, filtrado EPC, preajustes de región/frecuencia (FCC, ETSI, CHN, personalizado) y biblioteca de etiquetas guardadas para la placa de expansión UHF MTools.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/mtoolstec/fz-uhf-expansion)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
