---
title: "Samsung (Full)"
description: "Mando IR para aires acondicionados con protocolo Samsung."
pack: extra
category: "Infrared"
appid: "samsung_ac_remote"
lastUpdated: false
original: ["https://github.com/dappermint/samsung-ac-remote-flipper-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote"]
---
# Samsung (Full)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/samsung_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos / ACs</span>
</div>

Mando IR para aires acondicionados con protocolo Samsung.

![Captura de pantalla de Samsung (Full) en Flipper Zero](/pack/screens/samsung_ac_remote.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Subcarpeta** | `ACs` |
| **Ruta en SD** | `/ext/apps/Infrared/ACs/samsung_ac_remote.fap` |
| **Autor** | xMasterX |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/samsung_ac_remote) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/dappermint/samsung-ac-remote-flipper-app" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → ACs → Samsung (Full)` y apunta el LED IR del Flipper a un aire acondicionado Samsung.
- Usa la cruceta y `OK` para controlar `Power` (encender/apagar), `Mode` (`cool`/`heat`/`dry`/`fan`/`auto`), `Temp +/-` (`16`–`30 °C`, bloqueado en modo ventilador), `Fan` (`auto`/`low`/`med`/`high`) y `Swing` vertical.
- Cada pulsación envía la trama completa con estado de Samsung A/C; el estado se guarda automáticamente en `/ext/apps_data/samsung_ac_remote/state.txt`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/dappermint/samsung-ac-remote-flipper-app)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/samsung_ac_remote)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
