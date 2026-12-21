---
title: "NFC Maker"
description: "Crea archivos NFC para direcciones MAC Bluetooth, contactos, enlaces, correos electrónicos, teléfonos, texto y redes Wi-Fi."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Crea archivos NFC para direcciones MAC Bluetooth, contactos, enlaces, correos electrónicos, teléfonos, texto y redes Wi-Fi.

![Captura de pantalla de NFC Maker en Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_maker.fap` |
| **Autor** | @WillyJL |
| **Versión** | `2.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → NFC Maker` y elige una plantilla NDEF (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note` o `Empty`).
- Elige el tipo de etiqueta objetivo: `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K` o `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Rellena los campos (`Open`, `WPA 2 Personal` o `WPA 2 Enterprise` para Wi-Fi) y guarda el archivo `.nfc` generado en `/ext/nfc`.
- Emula o escribe el archivo guardado desde `NFC → Saved`; ten en cuenta que iOS/iPhone no admite algunos tipos NDEF como `Contact Vcard` y `WiFi Login`.

## Notas del paquete

crea etiquetas con URLs, Wi-Fi y otros datos.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
