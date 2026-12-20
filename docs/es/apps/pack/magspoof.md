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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Autor** | Zachary Weiss |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/magspoof) |

## Cómo usarla

- Conecta tu bobina/controlador transmisor MagSpoof (o lector) a pines GPIO configurables del Flipper y 5V (pin 1) si es necesario.
- Coloca los archivos de pistas de banda magnética en `/ext/mag` o `/ext/magspoof` y abre `Apps → GPIO → MagSpoof`.
- Configura `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat` e `Interpacket` y luego elige `Emulate`.

## Notas del paquete

Modo lectura por hummusec - + correcciones de GPIO y alimentación.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/zacharyweiss/magspoof_flipper)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
