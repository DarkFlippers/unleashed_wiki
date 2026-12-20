---
title: "Telink SWS"
description: "Maestro Telink SWire (SWS): sondea, lee RAM/registros y vuelca memoria flash SPI."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Maestro Telink SWire (SWS): sondea, lee RAM/registros y vuelca memoria flash SPI.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Autor** | ngxson |
| **Versión** | `0.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/telink_sws) |

## Cómo usarla

- Conecta las líneas SWS de Telink TLSR a los pines GPIO del Flipper `C0` (pin 16), `C1` (pin 15) y `C3` (pin 7) más GND.
- Abre `Apps → GPIO → Programmers → Telink SWS` y usa el comando CLI `sws` para sondear chips, leer RAM/registros y volcar la flash SPI.

## Notas del paquete

Maestro SWire (SWS) para chips Telink TLSR: sondea, lee RAM/registros y vuelca flash SPI por bitbang, controlado desde el comando CLI `sws`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/ngxson/flipper-telink)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
