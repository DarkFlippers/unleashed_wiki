---
title: "Better Mouse"
description: "Ratón USB remoto con motor de movimiento real: aceleración suave, diagonales reales, modo desplazamiento e inercia opcional."
pack: extra
category: "USB"
appid: "bettermouse"
lastUpdated: false
original: ["https://github.com/Timon-sys/Bettermouse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bettermouse"]
---
# Better Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bettermouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Ratón USB remoto con motor de movimiento real: aceleración suave, diagonales reales, modo desplazamiento e inercia opcional.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/bettermouse.fap` |
| **Autor** | timon |
| **Versión** | `1.2` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/bettermouse) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Timon-sys/Bettermouse" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta el Flipper por USB y abre `Apps → USB → Better Mouse`; arranca directamente en la pantalla de ratón de movimiento suave a tasa fija.
- Controles: la cruceta mueve (diagonales escaladas vectorialmente), `OK` clic izquierdo, mantener `OK` alterna bloqueo de arrastre (`OK` de nuevo suelta), toque en `Back` clic derecho, mantener `Back` + `OK` alterna desplazamiento, mantener `Back` `0.8s` abre el menú.
- Ajusta velocidades, rampa de aceleración, velocidad de scroll, tasa de reporte (por defecto `50 Hz`; súbela para superar el límite HID int8 de ~`6350 px/s`), modo hielo/deslizamiento, invertir Y/scroll y vibración de clic en `Settings`.
- Los ajustes se guardan en `/ext/apps_data/bettermouse/bettermouse.settings`; pulsa `Back` desde el menú para salir.

## Notas del paquete

Ratón USB remoto con aceleración, diagonales, desplazamiento e inercia.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Timon-sys/Bettermouse)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bettermouse)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/bettermouse)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
