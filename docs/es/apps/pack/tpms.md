---
title: "TPMS Reader"
description: "Usa Sub-GHz y RFID para leer o activar sensores TPMS."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Usa Sub-GHz y RFID para leer o activar sensores TPMS.

![Captura de pantalla de TPMS Reader en Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Autor** | @wosk |
| **Versión** | `2.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/tpms) |

## Cómo usarla

- Abre `Apps → Sub-GHz → Sensors → TPMS Reader`, elige `Read TPMS` y ajusta `Frequency:`, `Hopping:` o `Modulation:` (FSK/OOK) para recibir paquetes de sensores.
- Para sensores en reposo, elige `Relearn` (o `Relearn 125kHz`), acerca la parte trasera del Flipper Zero a la válvula y pulsa `Right` para emitir un pulso de activación de 125 kHz durante 1 segundo.
- Usa `Lock Keyboard` durante la supervisión (admite `5V GPIO (pin 1)` para módulos Sub-GHz externos).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/wosk/flipperzero-tpms)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/tpms)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
