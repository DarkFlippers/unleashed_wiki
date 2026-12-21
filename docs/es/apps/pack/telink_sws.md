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

![Captura de pantalla de Telink SWS en Flipper Zero](/pack/screens/telink_sws.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta `SWS` del objetivo a `C0` (`pin 16`), `C1` (`pin 15`) o `C3` (`pin 7`) del Flipper, `VCC` del objetivo a `3V3` (`pin 9`) y `GND` a `GND`.
- Abre `Apps → GPIO → Programmers → Telink SWS` y ejecuta `sws help` en la CLI del Flipper para ver comandos y estado de pines/temporización.
- Inicializa un chip TLSR con `sws power on`, `sws pin c0` y `sws act`, y luego identifícalo con `sws id` y `sws jedec`.
- Vuelca flash SPI verificada a la tarjeta SD con comandos como `sws dump 0 0x80000 /ext/fw.bin`.

## Notas del paquete

Maestro SWire (SWS) para chips Telink TLSR: sondea, lee RAM/registros y vuelca flash SPI por bitbang, controlado desde el comando CLI `sws`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/ngxson/flipper-telink)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
