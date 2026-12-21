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

![Captura de pantalla de UHF Expansion en Flipper Zero](/pack/screens/uhf_expansion.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta la expansión UHF MTools por USART (115200 baudios): `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→`RST` activo en bajo, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Abre `Apps → GPIO → UHF → UHF Expansion` para `Inventory Scan` (incluye etiquetas sin EPC vía TID), `TID Decoder`, `EPC Fuzzing` y `EPC ASCII` (editor EPC de 96 bits / 12 caracteres).
- Usa `EPC Filter` para pitar/mostrar coincidencias ASCII sin distinguir mayúsculas (`Back` edita el filtro, `Right` alterna vista solo lista) y leer/escribir selectivamente bancos EPC, TID o User.
- Configura preajustes de región (`FCC`, `ETSI`, `CHN`, personalizado) y potencia RF de `0`–`20 dBm`; las bibliotecas guardadas se almacenan en `/ext/apps_data/uhf_expansion/`.

## Notas del paquete

Inventario UHF RFID, lectura/escritura de memoria de etiquetas, filtrado EPC, preajustes de región/frecuencia (FCC, ETSI, CHN, personalizado) y biblioteca de etiquetas guardadas para la placa de expansión UHF MTools.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/mtoolstec/fz-uhf-expansion)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
