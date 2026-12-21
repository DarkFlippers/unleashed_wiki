---
title: "NFC Magic"
description: "Aplicación para escribir en etiquetas NFC con sector 0 modificable."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Aplicación para escribir en etiquetas NFC con sector 0 modificable.

![Captura de pantalla de NFC Magic en Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | NFC |
| **Subcarpeta** | `MIFARE` |
| **Ruta en SD** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Versión** | `2.4` |
| **Catálogo oficial** | [Oficial (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## Cómo usarla

- Abre `Apps → NFC → MIFARE → NFC Magic` y acerca una etiqueta mágica (con sector 0 reescribible) al Flipper para identificarla.
- Usa `Write` (con un archivo `.nfc`), `Write UID`, `Dump` o `Wipe` para programar o borrar la etiqueta.
- Ejecuta opciones específicas del chip como `Auth With Password`, `Change password`, `Set Shadow Mode` y los ajustes de Direct Write Mode según necesites.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/nfc_magic)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
