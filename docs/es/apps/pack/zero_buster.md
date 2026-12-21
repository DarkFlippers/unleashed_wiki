---
title: "Zero Buster"
description: "Utilidad de teclado USB y comunicación serie con scripts predefinidos integrados."
pack: extra
category: "USB"
appid: "zero_buster"
lastUpdated: false
original: ["https://github.com/Racso/fzero-apps/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zero_buster"]
---
# Zero Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/zero_buster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Utilidad de teclado USB y comunicación serie con scripts predefinidos integrados.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/zero_buster.fap` |
| **Autor** | Javier Julve (@DonJulve) |
| **Versión** | `1.3` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/racso_zero) |

## Cómo usarla

- Conecta el Flipper Zero por USB y abre `Apps → USB → Zero Buster` para ejecutar preajustes integrados de teclado HID y puerto serie.
- Coloca scripts personalizados en `/ext/apps_data/zero_buster/payloads` o edita `custom_hid.txt`; las salidas capturadas se guardan en `loot/`.
- Los archivos de distribución de teclado (`.kl`) se cargan desde `/ext/badusb/assets/layouts`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Racso/fzero-apps/tree/main)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zero_buster)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/racso_zero)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
