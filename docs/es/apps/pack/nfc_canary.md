---
title: "NFC Canary"
description: "Detector pasivo de lectura NFC no autorizada: avisa cuando un lector interroga al dispositivo."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Detector pasivo de lectura NFC no autorizada: avisa cuando un lector interroga al dispositivo.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Autor** | antitree |
| **Versión** | `0.2` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Abre `Apps → NFC → NFC Canary` y deja el Flipper Zero donde quieras vigilar la presencia de lectores NFC activos.
- Espera la alarma cuando un lector externo interrogue al dispositivo; los eventos se registran en `/ext/apps_data/nfc_canary/events.csv`.

## Notas del paquete

Detector pasivo de skimming NFC: activa una alarma cuando un lector interroga al dispositivo.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/antitree/nfc_canary)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
