---
title: "DCF77 Transmitter"
description: "Laboratorio emulador de relojes radiocontrolados con DCF77, MSF, WWVB, JJY y otros, además de numerosas funciones de depuración."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas / Clocks</span>
</div>

Laboratorio emulador de relojes radiocontrolados con DCF77, MSF, WWVB, JJY y otros, además de numerosas funciones de depuración.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Clocks` |
| **Ruta en SD** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Autor** | @arha |
| **Versión** | `2.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/dcf77) |

## Cómo usarla

- Abre `Apps → Tools → Clocks → DCF77 Transmitter`, elige una señal horaria (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` o `HBG`) en `Signal & LF` y pulsa `Start`.
- Usa `Advanced` para configurar `Time warp` (pausar, invertir o escalar la velocidad del tiempo), `Tx Ratio` o una frecuencia LF personalizada (`20–200 kHz`).
- Activa salidas `SubGHz` o `Debug` (banda base/RF en GPIO configurable, LED, zumbador); los ajustes se guardan en `/ext/apps_data/dcf77`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/arha/flipper-dcf77)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
