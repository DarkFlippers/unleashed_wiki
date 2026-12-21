---
title: "MFP Reader"
description: "Lector, volcador y emulador para MIFARE Plus SL3."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Lector, volcador y emulador para MIFARE Plus SL3.

![Captura de pantalla de MFP Reader en Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Subcarpeta** | `MIFARE` |
| **Ruta en SD** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Autor** | Defensor7 |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/mfp_reader) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → MIFARE → MFP Reader`, selecciona `Read card` y apoya una tarjeta MIFARE Plus SL3 en la parte trasera del Flipper para ver `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Pulsa `Right` (`Dump`) para ejecutar un ataque de diccionario con las claves integradas más archivos `.dic` extra en la SD; una cuadrícula en vivo marca los sectores con `KeyA` y `KeyB` recuperadas.
- Inspecciona bloques en `View dump`, guarda volcados `.mfp` versionados en `/ext/apps_data/mfp_reader` o abre `Saved cards` para `Emulate` o `Delete`.
- Elige `Writable` (conserva escrituras del lector) o `Read-only (discard)` para emulación SL3 completa; los volcados solo de emulación también pueden colocarse en `/ext/mfp_emuonly`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/mfp_reader)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
