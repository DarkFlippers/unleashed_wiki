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

![Captura de pantalla de NFC Canary en Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Autor** | antitree |
| **Versión** | `0.2` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → NFC Canary` para vigilar pasivamente lectores NFC activos de 13.56 MHz (nunca transmite; las tarjetas/etiquetas pasivas no lo disparan).
- Al iniciar, pulsa `OK` → `OK` para probar la alerta, luego pulsa `Back` para armarlo y guarda el Flipper en tu bolsillo o mochila.
- Comprueba la detección apoyando un móvil desbloqueado con NFC activo en la parte trasera del Flipper.
- Los eventos de lectores detectados se registran automáticamente en `/ext/apps_data/nfc_canary/events.csv`.

## Notas del paquete

Detector pasivo de skimming NFC: activa una alarma cuando un lector interroga al dispositivo.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/antitree/nfc_canary)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
