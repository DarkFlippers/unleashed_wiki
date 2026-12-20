---
title: "Z5Flip"
description: "Z5Flip: editor de bases de llaves IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: editor de bases de llaves IronLogic Z-5R.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Autor** | Tobirg |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/z5flip) |

## Cómo usarla

- Conecta una EEPROM I2C IronLogic Z-5R (24C64/24C32) a `C0` (pin 16, SCL) y `C1` (pin 15, SDA) del Flipper.
- Abre `Apps → GPIO → Programmers → Z5Flip` para leer, editar, marcar, borrar y escribir entradas de la base de llaves.
- Importa o exporta archivos `.bin` BaseZ5R en `/ext/apps_data/z5flip`, o exporta llaves como `.ibtn` (`/ext/ibutton`) y `.rfid` (`/ext/lfrfid`).

## Notas del paquete

Lee, edita y escribe bases de llaves de controladores de acceso IronLogic Z-5R directamente por EEPROM I2C (24C64/24C32), con importación/exportación BaseZ5R `.bin` y exportación de llaves `.ibtn`/`.rfid`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/Tobirg/z5flip)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
