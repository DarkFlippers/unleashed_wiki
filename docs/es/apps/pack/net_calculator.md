---
title: "Net Calculator"
description: "Calculadora sin conexión de subredes IPv4 VLSM."
pack: extra
category: "Tools"
appid: "net_calculator"
lastUpdated: false
original: ["https://www.wolfror.com/products/netcalculator-for-flipper-zero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator"]
---
# Net Calculator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/net_calculator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Calculadora sin conexión de subredes IPv4 VLSM.

![Captura de pantalla de Net Calculator en Flipper Zero](/pack/screens/net_calculator.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/net_calculator.fap` |
| **Autor** | WolfRor |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/net_calculator) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/WolfRorDev/Net-Calculator-for-Flipper-Zero" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Net Calculator`, fija la `IP` de la red padre (4 octetos decimales, normalizada automáticamente a dirección de red) y `Prefix` (`/8` a `/30`).
- Selecciona `Add host request` para añadir hasta 16 conteos de hosts por subred (ordenados automáticamente de mayor a menor con detección de desbordamiento).
- Abre `Requests` (`Up`/`Down` para elegir, `OK` para eliminar) para editar la lista o elige `Reset` para borrar todas las entradas.
- Selecciona `Calculate` para calcular sin conexión direcciones de red IPv4 VLSM, primer/último host utilizable y broadcast.

## Notas del paquete

Calculadora de redes y subredes IP.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://www.wolfror.com/products/netcalculator-for-flipper-zero)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/net_calculator)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
