---
title: "Sub-GHz WarDriving"
description: "Recopila y guarda automáticamente señales Sub-GHz con un módulo GPS (NMEA-UART), basada en funciones de Momentum FW (por @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Recopila y guarda automáticamente señales Sub-GHz con un módulo GPS (NMEA-UART), basada en funciones de Momentum FW (por @WillyJL).

![Captura de pantalla de Sub-GHz WarDriving en Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Autor** | Dmitry422 |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un módulo GPS NMEA por UART (`TX 13` / `RX 14` o LPUART `C0`/`C1`) y luego abre `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Configura `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency` y `Modulation` (además de `Bin RAW` o `Remove Duplicates`).
- Inicia el escaneo para guardar automáticamente capturas Sub-GHz geoetiquetadas en `/ext/subghz/wardriving`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Dmitry422/subghz_wardriving)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
