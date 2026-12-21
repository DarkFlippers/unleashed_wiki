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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/DarkFlippers/flipper-dallas-tester" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → iButton → Dallas Tester`, elige `Test` (medidor de banco de solo lectura; nunca escribe) y apoya una llave o virgen DS1990A/RW1990/TM1990 en los contactos iButton del Flipper.
- Verifica `FAM` (`01` para DS1990), `CRC ok`, mediana `tPDL` (`~100–160 µs` es saludable; clones en `80–90 µs` fallan en porteros estrictos como Vizit), rango `lo`-`hi` y jitter `sdN` (`sd0`–`sd2` es estable).
- También muestra la mediana de retardo `tPDH` y `n=N` pulsos válidos de 24 reinicios por lote.
- Un solo parpadeo verde del LED confirma detección de llave; `Bus low / Check contacts` indica bus 1-Wire en corto o bloqueado.

## Notas del paquete

Medidor de banco de solo lectura de tPDL y código de familia para llaves y blancos iButton / Dallas (DS1990A, RW1990, TM1990…).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
