---
title: "MagSpoof"
description: "Permite la transmisión inalámbrica de datos de banda magnética."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Permite la transmisión inalámbrica de datos de banda magnética.

![Captura de pantalla de MagSpoof en Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Autor** | Zachary Weiss |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/magspoof) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa transmisora MagSpoof de puente H y bobina (p. ej., Multi Pass, flipspoof, Electronic Cats Magspoof; solo emula, no lee) a los GPIO por defecto `A7`, `A6`, `A4` (reasignables) y `5V` (pin 1) si hace falta.
- El primer inicio crea `/ext/apps_data/magspoof/` con plantillas `.mag` de ejemplo (también lee `/ext/mag` o `/ext/magspoof`); abre `Apps → GPIO → MagSpoof`.
- Configura `Input pin`, `Output pin`, `TX via` (GPIO o RFID/NFC/RF/Piezo interno experimental), `Clock`, `Track`, `Reverse`, `Repeat` e `Interpacket`, y elige `Emulate`.
- Coloca la esquina de la bobina directamente sobre el cabezal lector y prueba ligeros cambios de ángulo y profundidad en lectores apantallados.

## Notas del paquete

Modo lectura por hummusec - + correcciones de GPIO y alimentación.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/zacharyweiss/magspoof_flipper)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
