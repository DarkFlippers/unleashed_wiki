---
title: "Mifare Fuzzer"
description: "Emula tarjetas MIFARE Classic con distintos UIDs para comprobar cómo reacciona un lector."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Emula tarjetas MIFARE Classic con distintos UIDs para comprobar cómo reacciona un lector.

![Captura de pantalla de Mifare Fuzzer en Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Subcarpeta** | `MIFARE` |
| **Ruta en SD** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Autor** | @spheeere98 @Sil333033 |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## Cómo usarla

- Abre `Apps → NFC → MIFARE → Mifare Fuzzer` y elige `Classic 1k`, `Classic 4k`, `Ultralight` o `From file` (`.nfc` en `/ext/nfc`).
- Selecciona `Test Values`, `Random Values` o `Load UIDs from file` (listas `.txt` en `/ext/mifare_fuzzer`).
- Acerca el Flipper a un lector para rotar UID emulados y probar cómo responde el lector.

## Notas del paquete

Corregido el fallo al salir. / ¡Actualización!: Portada a la nueva API de NFC por @Sil333033.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/spheeere98/mifare_fuzzer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/mifare_fuzzer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
