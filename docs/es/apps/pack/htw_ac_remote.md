---
title: "HTW"
description: "Mando a distancia IR para aires acondicionados HTW."
pack: extra
category: "Infrared"
appid: "htw_ac_remote"
lastUpdated: false
original: ["https://github.com/sokogen/flipperzero-htw-ac-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote"]
---
# HTW

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/htw_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos / ACs</span>
</div>

Mando a distancia IR para aires acondicionados HTW.

![Captura de pantalla de HTW en Flipper Zero](/pack/screens/htw_ac_remote.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Subcarpeta** | `ACs` |
| **Ruta en SD** | `/ext/apps/Infrared/ACs/htw_ac_remote.fap` |
| **Autor** | sokogen |
| **Versión** | `1.2` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/htw_ac_remote) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/sokogen/flipperzero-htw-ac-remote" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → ACs → HTW` (diseño vertical) y apunta el LED IR del Flipper a un aire acondicionado HTW.
- Navega filas con `Up`/`Down`, botones dentro de una fila con `Left`/`Right`, `OK` para activar/seleccionar y `Back` para volver o salir.
- Ajusta `Mode` (`Off`/`Cool`/`Auto`/`Dry`/`Heat`/`Fan`), `Fan` (`Auto`/`Low`/`Med`/`High`), temperatura (`17–30°C` con `-`/`+`) y opciones (`Swing`, `Turbo`, `Fresh`, `LED`, `Clean`).
- Usa `Timer` (`Left`/`Right` para `0.5h`–`24h`, `OK` para enviar) para encendido/apagado automático, y activa `Save state` en `Setup` para guardarlo en `/ext/apps_data/htw_ac_remote/state.txt`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/sokogen/flipperzero-htw-ac-remote)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/htw_ac_remote)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
