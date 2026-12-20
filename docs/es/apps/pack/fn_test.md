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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autor** | Igor Danilov |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/fn_test) |

## Cómo usarla

- Abre `Apps → GPIO → Testers → FN Tester` y sigue el diagrama de cableado en pantalla para conectar una unidad fiscal FN/FN-M por UART (`TX` 13 / `RX` 14) o LPUART (`C0`/`C1`).
- Inspecciona la identidad de la unidad, su estado fiscal y los contadores de vida útil en pantalla; los ajustes se guardan en `/ext/apps_data/fn_test/settings.txt`.

## Notas del paquete

Comprobador de banco para unidades fiscales (FN/FN-M) de cajas registradoras rusas por UART: identidad, estado fiscal, contadores de vida útil y diagrama de cableado en pantalla.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/polarikus/flipper-zero_fn_tester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
