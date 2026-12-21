---
title: "Chief Cooker"
description: "Utilidad Sub-GHz para interactuar con dispositivos de cocina / sous-vide inalámbricos compatibles por RF."
pack: extra
category: "Sub-GHz"
appid: "chief_cooker"
lastUpdated: false
original: ["https://github.com/denr01/FZ-ChiefCooker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker"]
---
# Chief Cooker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/chief_cooker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Utilidad Sub-GHz para interactuar con dispositivos de cocina / sous-vide inalámbricos compatibles por RF.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/chief_cooker.fap` |
| **Autor** | Denr01 |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/denr01/FZ-ChiefCooker" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Chief Cooker` para recibir, decodificar, editar y transmitir señales de buscapersonas de restaurante (p. ej., Retekess T111, iBells ZJ-68).
- Las señales capturadas decodifican número de estación, número de buscapersonas y acción (`Ring`/`Mute`/etc.); cambia la codificación en tiempo real si falla la autodetección.
- Edita el número de buscapersonas o la acción para reenviar a uno solo o hacer sonar todos a la vez, y guarda estaciones con nombre en categorías de patio de comidas.
- Las estaciones y ajustes se guardan en `/ext/apps_data/chief_cooker/stations` y `config.fff`; admite módulo `CC1101` externo (`5V GPIO` pin 1) para mayor alcance.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/denr01/FZ-ChiefCooker)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
