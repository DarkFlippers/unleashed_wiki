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

![Captura de pantalla de Specter en Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/specter.fap` |
| **Autor** | at0m-b0mb |
| **Versión** | `3.1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/specter) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → Specter` para detectar pasivamente campos NFC activos de 13.56 MHz sin transmitir.
- Elige `Sweep` para localizar un lector, `Fingerprint` para clasificar su comportamiento, `Site Survey` para revisar una sala o `Watch Mode` para vigilancia desatendida.
- Ajusta `Sensitivity`, `Survey time`, `Meter scale` y alertas (`Sound`, `Vibrate`, `LED`, `Stealth`) según tu entorno.
- Activa `Save findings` para registrar detecciones en `/ext/apps_data/specter/logbook.csv` y `logbook.txt`, o bórralas con `Clear logbook...`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
