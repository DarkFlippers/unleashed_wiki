---
title: "NFC APDU Runner"
description: "Ejecuta comandos APDU desde archivos de script."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Ejecuta comandos APDU desde archivos de script.

![Captura de pantalla de NFC APDU Runner en Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Autor** | SpenserCai |
| **Versión** | `0.3` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">documentación original</a>.</p>

- Guarda scripts `.apduscr` en `/ext/apps_data/nfc_apdu_runner` con `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (o `iso14443_4b`) y `Data: ["<HEX>", ...]`.
- Abre `Apps → NFC → NFC APDU Runner`, selecciona `Load Script` y apoya la tarjeta ISO14443-4A/4B objetivo en la parte trasera del Flipper para ejecutar los comandos.
- Consulta las respuestas APDU en vivo en pantalla y guarda los resultados en archivos `.apdures` para decodificación por plantilla/TLV en la plataforma web complementaria NARD.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/SpenserCai/nfc_apdu_runner)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
