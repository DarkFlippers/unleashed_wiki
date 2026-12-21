---
title: "FN Tester"
description: "Comprobador para unidades fiscales (FN/FN-M) de cajas registradoras rusas."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Comprobador para unidades fiscales (FN/FN-M) de cajas registradoras rusas.

![Captura de pantalla de FN Tester en Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autor** | Igor Danilov |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/fn_test) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una unidad fiscal FN/FN-M al UART del Flipper: `TX` (pin 13), `RX` (pin 14), `GND` y `+3.3V` (o LPUART `C0`/`C1`); la detección de expansión se desactiva durante el uso mientras el registro USB sigue activo.
- Abre `Apps → GPIO → Testers → FN Tester` (elige EN/RU al primer inicio o en `Language / Язык`; guardado en `/ext/apps_data/fn_test/settings.txt`) y consulta el diagrama de pines integrado si hace falta.
- Lee serie FN, fase del ciclo de vida, números de turno/recibo, estado OFD, versiones FFD, tipo MGM frente a producción, memoria restante de 5 años/30 días e indicadores de aviso.
- Navega resultados con `Up`/`Down` (líneas), `Left`/`Right` (páginas o botones de confirmación), `OK` (abrir/confirmar) y `Back` (volver); el borrado de unidades de prueba MGM (`60 16`) pide confirmación y no puede cancelarse (~30 s).

## Notas del paquete

Comprobador de banco para unidades fiscales (FN/FN-M) de cajas registradoras rusas por UART: identidad, estado fiscal, contadores de vida útil y diagrama de cableado en pantalla.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/polarikus/flipper-zero_fn_tester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
