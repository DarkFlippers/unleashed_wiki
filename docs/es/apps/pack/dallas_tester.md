---
title: "Dallas Tester"
description: "Comprobador de solo lectura para llaves y blancos Dallas iButton: mide el tiempo en bajo de detección de presencia 1-Wire (tPDL) con el contador de ciclos DWT, mostrando rango/jitter, tPDH y código de familia. Nunca escribe en la llave."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Comprobador de solo lectura para llaves y blancos Dallas iButton: mide el tiempo en bajo de detección de presencia 1-Wire (tPDL) con el contador de ciclos DWT, mostrando rango/jitter, tPDH y código de familia. Nunca escribe en la llave.

![Captura de pantalla de Dallas Tester en Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | iButton |
| **Ruta en SD** | `/ext/apps/iButton/dallas_tester.fap` |
| **Autor** | mishamyte |
| **Versión** | `0.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Abre `Apps → iButton → Dallas Tester` y elige `Test` (medidor de banco de solo lectura; nunca escribe en las llaves).
- Apoya una llave o etiqueta virgen Dallas iButton (DS1990A, RW1990, TM1990) contra los contactos iButton del Flipper.
- Verifica `FAM` (`01` para DS1990), `CRC ok` y la mediana `tPDL` (~100–160 µs indica una etiqueta virgen fiable para porteros estrictos).

## Notas del paquete

Medidor de banco de solo lectura de tPDL y código de familia para llaves y blancos iButton / Dallas (DS1990A, RW1990, TM1990…).

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
