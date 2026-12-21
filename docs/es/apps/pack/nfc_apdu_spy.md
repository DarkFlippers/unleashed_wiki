---
title: "NFC Apdu Spy"
description: "Emula una tarjeta ISO14443-4A y registra todos los comandos APDU enviados desde un teléfono."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Emula una tarjeta ISO14443-4A y registra todos los comandos APDU enviados desde un teléfono.

![Captura de pantalla de NFC Apdu Spy en Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Autor** | Menrix (Don_Key_Moustache) |
| **Versión** | `1.0.2` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → NFC Apdu Spy`, elige un perfil `.txt` en `/ext/apps_data/nfc_apdu_spy/profiles` (o usa `Scan` en una etiqueta real para crear uno) e inicia la escucha.
- Acerca un móvil o lector al Flipper para emular la etiqueta ISO14443-4A / ISO-DEP y ver APDUs y respuestas bidireccionales en vivo; al salir guarda registros `.txt` fechados en `/ext/apps_data/nfc_apdu_spy`.
- Controles: `Left`/`Right` o pulsación larga en `OK` alternan vista 1-bit/Gris, `Back` detiene el espionaje (ofrece guardar) y mantener `OK` en la lista de etiquetas renombra o elimina un perfil.
- Edita archivos `.txt` de perfil con `# Name`, `UID`, `ATQA`, `SAK`, `ATS` y reglas `<APDU> <reply>` (usa `*` como respuesta comodín por defecto).

## Notas del paquete

Emula una etiqueta ISO14443-4A / ISO-DEP con perfiles editables y registra todos los comandos APDU y respuestas en directo y en `apps_data/nfc_apdu_spy`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Menrix/NFC_Apdu_Spy)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
