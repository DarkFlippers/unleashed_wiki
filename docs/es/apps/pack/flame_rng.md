---
title: "Flame RNG"
description: "Generador de números aleatorios pensado para usarse con llamas y otras fuentes infrarrojas."
pack: extra
category: "Infrared"
appid: "flame_rng"
lastUpdated: false
original: ["https://github.com/OrionW06/Flame-RNG", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng"]
---
# Flame RNG

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flame_rng.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Generador de números aleatorios pensado para usarse con llamas y otras fuentes infrarrojas.

![Captura de pantalla de Flame RNG en Flipper Zero](/pack/screens/flame_rng.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/flame_rng.fap` |
| **Autor** | OrionW06 |
| **Versión** | `0.3` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flame_rng) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/OrionW06/Flame-RNG" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → Flame RNG` y apunta el receptor IR del Flipper a una llama (como un encendedor) u otra fuente IR variable.
- Muestrea fluctuaciones IR usando los controles en pantalla para generar valores aleatorios guardados en `/ext/random_gen`.
- Solo herramienta de prueba de concepto: la entropía IR obtenida de una llama es demasiado limitada para uso criptográfico o crítico de seguridad.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/OrionW06/Flame-RNG)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flame_rng)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
