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

![Captura de pantalla de Z5Flip en Flipper Zero](/pack/screens/z5flip.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">documentación original</a>.</p>

- Desconecta la alimentación de 12V del Z-5R y cablea su cabezal de puentes 2x4: `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (alimentación EEPROM)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`); deja el pin `1` sin conectar.
- Abre `Apps → GPIO → Programmers → Z5Flip` (`Info / connection` muestra el cableado) y ejecuta `Read: controller / file` (autoguarda `controller_last.bin` o carga `.bin` de 4/8 KB desde `/ext/apps_data/z5flip/`).
- En `Base`, usa `Add key` (Normal/Master/Blocking/Inactive vía iButton DS1990, RFID EM4100/H10301, `.ibtn`/`.rfid` o 12 dígitos hex) y `Set open time`.
- Usa `Edit keys list` para filtrar, cambiar tipos, borrar o exportar a `/ext/ibutton/` y `/ext/lfrfid/`, luego `Save to: controller / file / both` (verificado con aviso de respaldo) o `Erase controller`.

## Notas del paquete

Lee, edita y escribe bases de llaves de controladores de acceso IronLogic Z-5R directamente por EEPROM I2C (24C64/24C32), con importación/exportación BaseZ5R `.bin` y exportación de llaves `.ibtn`/`.rfid`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Tobirg/z5flip)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
