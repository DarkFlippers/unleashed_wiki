---
title: "Seos Compatible"
description: "Lector y emulador compatible con Seos."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Lector y emulador compatible con Seos.

![Captura de pantalla de Seos Compatible en Flipper Zero](/pack/screens/seos.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Subcarpeta** | `Access` |
| **Ruta en SD** | `/ext/apps/NFC/Access/seos.fap` |
| **Autor** | bettse |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/seos) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → Access → Seos Compatible` y elige `Read NFC`, `Start BLE Reader`, `Saved` o `Saved (Seader)`.
- Ejecuta `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` o `Inspect` sobre una credencial cargada.
- Usa por defecto claves en ceros (`00`) y ADF OID `030107090000000000`; coloca `keys.txt` en `/ext/apps_data/seos/` para cargar claves personalizadas automáticamente.
- Añade conjuntos extra `*_keys.txt` en `/ext/apps_data/seos/` y selecciónalos con Key Switcher; los archivos `.txt` de Seader se cargan desde `/ext/apps_data/seader`.
- Para hardware externo, conecta `UART` (`TX` pin 13 / `RX` pin 14) o `LPUART` (`C0` / `C1`) con `5V` GPIO (`pin 1`).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/bettse/seos_compatible)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
