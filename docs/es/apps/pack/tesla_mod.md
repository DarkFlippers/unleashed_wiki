---
title: "Tesla Mod"
description: "Kit de herramientas CAN bus para Tesla: omisión de restricción regional FSD, eliminación de avisos de volante, panel BMS y más. Requiere módulo CAN."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Kit de herramientas CAN bus para Tesla: omisión de restricción regional FSD, eliminación de avisos de volante, panel BMS y más. Requiere módulo CAN.

![Captura de pantalla de Tesla Mod en Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Autor** | hypery11 |
| **Versión** | `2.16.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa CAN Add-On al GPIO del Flipper (`A4`, `A6`, `A7`, `B3`) y enlázala al bus CAN del vehículo Tesla (Model 3/Y/S/X).
- Abre `Apps → GPIO → Tesla Mod` y elige `HW3`, `HW4 (FSD V14)` o Legacy (`HW1`/`HW2`), o deja que `0x398` detecte el hardware automáticamente.
- Usa el panel BMS en vivo, diagnósticos, eliminador de avisos, conmutadores del vehículo (`Hazard Lights`, `Auto Wipers Off`) o `TLSSC Restore` (`0x331`).
- Nota: las funciones FSD requieren licencia FSD activa de Tesla (las herramientas no FSD no la necesitan) y las modificaciones CAN conllevan riesgo de bloqueo por VIN; las capturas se guardan en `/ext/apps_data/tesla_mod/captures`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/hypery11/flipper-tesla-fsd)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
