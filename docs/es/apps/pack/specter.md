---
title: "Specter"
description: "Barrido de contravigilancia: detecta pasivamente campos activos de lectores o skimmers NFC de 13.56 MHz cercanos (skimmers ocultos en TPV, lectores de puertas sospechosos) con el chip NFC integrado."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Barrido de contravigilancia: detecta pasivamente campos activos de lectores o skimmers NFC de 13.56 MHz cercanos (skimmers ocultos en TPV, lectores de puertas sospechosos) con el chip NFC integrado.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/specter.fap` |
| **Autor** | at0m-b0mb |
| **Versión** | `3.1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/specter) |

## Cómo usarla

- Abre `Apps → NFC → Specter` y ejecuta `Sweep - find it` para detectar pasivamente campos activos de 13.56 MHz, o `Fingerprint - type` para clasificar un lector.
- Ajusta `Sensitivity`, `Survey time`, `Meter scale` y los modos de alerta (`Sound`, `Vibrate`, `LED`, `Stealth`) para tu barrido.
- Activa `Save findings` para registrar detecciones en `/ext/apps_data/specter/logbook.csv` y `logbook.txt`, o borra el historial con `Clear logbook...`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
