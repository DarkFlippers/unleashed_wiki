---
title: "NFC Stock Manager"
description: "Gestiona artículos de inventario mediante etiquetas NFC."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Gestiona artículos de inventario mediante etiquetas NFC.

![Captura de pantalla de NFC Stock Manager en Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Autor** | Endika |
| **Versión** | `0.1.7` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/nfc_stock_manager) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → NFC Stock Manager` y selecciona `Scan tag` para abrir un artículo existente por UID (editando existencias, stock mínimo y ubicación) o crear uno nuevo.
- Explora `Inventory` para listar, `Edit` o `Delete` artículos, o usa `Reset stock to 0` / `Clear all inventory` para empezar de cero.
- En `Settings → Select warehouse`, usa `New database`, `Switch existing` o `Rename current` para archivos `.bin` en `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Ejecuta `Settings → Export CSV` para exportar la base de datos del almacén activo a `.csv`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Endika/flipper-nfc-stock)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/nfc_stock_manager)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
