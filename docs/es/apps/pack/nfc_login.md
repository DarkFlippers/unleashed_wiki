---
title: "NFC Login"
description: "Inicio de sesión en el escritorio mediante NFC usando USB HID o BLE HID."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Inicio de sesión en el escritorio mediante NFC usando USB HID o BLE HID.

![Captura de pantalla de NFC Login en Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_login.fap` |
| **Autor** | Play2BReal |
| **Versión** | `1.1.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta el Flipper a tu ordenador por USB HID o BLE HID y abre `Apps → NFC → NFC Login` (el primer inicio ofrece un código de acceso opcional AES-256-CBC vinculado al enclave seguro del Flipper).
- Elige `Add NFC Card` (o importa desde `.nfc`), ponle nombre, acerca la etiqueta y asigna una contraseña; gestiona las entradas en `List Cards` (almacenadas en `/ext/apps_data/nfc_login`).
- Selecciona `Start Scan` y acerca una etiqueta registrada para escribir automáticamente su contraseña; pulsa `Back` para detener el escaneo.
- En `Settings`, cambia entre USB/BLE, ajusta retardos, comportamiento de Intro, distribuciones `.kl` (`/ext/badusb/assets/layouts`) o `Active Scan` (`ON` mantiene el campo activo; `OFF` exige pulsar `OK` en cada lectura).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Play2BReal/NFC-Login)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
