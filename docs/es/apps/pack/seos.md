---
title: "Seos Compatible"
description: "Lector y emulador compatible con Seos."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Lector y emulador compatible con Seos.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Subcarpeta** | `Access` |
| **Ruta en SD** | `/ext/apps/NFC/Access/seos.fap` |
| **Autor** | bettse |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/seos) |

## Cómo usarla

- Abre `Apps → NFC → Access → Seos Compatible` y elige `Read NFC`, `Start BLE Reader`, `Saved` o `Saved (Seader)`.
- Ejecuta `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` o `Inspect` sobre una credencial cargada.
- Para hardware externo, conecta `UART (TX 13 / RX 14)` o `LPUART (C0 / C1)` con `5V GPIO (pin 1)`; los archivos `.txt` de Seader se cargan desde `/ext/apps_data/seader`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/bettse/seos_compatible)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
