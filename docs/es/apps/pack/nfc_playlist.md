---
title: "NFC Playlist"
description: "Herramienta para recorrer y emular una lista de tarjetas NFC."
pack: extra
category: "NFC"
appid: "nfc_playlist"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist"]
---
# NFC Playlist

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_playlist.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Herramienta para recorrer y emular una lista de tarjetas NFC.

![Captura de pantalla de NFC Playlist en Flipper Zero](/pack/screens/nfc_playlist.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_playlist.fap` |
| **Autor** | @acegoal07 |
| **Versión** | `3.4` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → NFC Playlist` y usa `Create Playlist`, `Edit playlist`, `Rename` o `Delete` (`Add`/`Remove`/`Move` elementos) para gestionar listas.
- Los archivos `.txt` de lista contienen una ruta `.nfc` por línea (p. ej. `/ext/nfc/link.nfc`) en `/ext/apps_data/nfc_playlist/playlists` (u otra carpeta de la SD).
- Elige `Select playlist` para recorrer y emular automáticamente cada tarjeta `.nfc`.
- Configura `Emulate time`, `Delay time`, `LED indicator`, `Skip errors`, `Loop`, `Time controls` y `User controls` (salto/retroceso manual) en `Settings`, y ejecuta `Save settings`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
