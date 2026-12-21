---
title: "MIFARE Classic Editor"
description: "Aplicación para ver y editar archivos .nfc de MIFARE Classic."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Aplicación para ver y editar archivos .nfc de MIFARE Classic.

![Captura de pantalla de MIFARE Classic Editor en Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | NFC |
| **Subcarpeta** | `MIFARE` |
| **Ruta en SD** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Autor** | TollyH |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/mfc_editor) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → MIFARE → MIFARE Classic Editor` y carga un volcado `.nfc` guardado de MIFARE Classic Mini (0.3K), 1K o 4K (UID de 4 o 7 bytes).
- Explora datos por sector y bloque para editar bloques en crudo o campos dedicados (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`).
- En tarjetas con UID de 4 bytes, usa la comprobación `BCC` integrada para detectar y corregir bytes BCC inválidos; si existe un archivo sombra `.shd` de emulación, elige editar el `.nfc` o el `.shd`.
- Los valores entre corchetes de los bits de acceso muestran los bits de comprobación esperados y se autocorrigen al editar; unos bits de comprobación inválidos inutilizan todo un sector en tarjetas reales, y una `Key B` legible no puede autenticar.

## Notas del paquete

edita volcados directamente en el Flipper.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/mfc_editor)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
