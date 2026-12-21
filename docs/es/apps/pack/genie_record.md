---
title: "Genie Door Recorder"
description: "Extrae los códigos de un mando de garaje Genie a un archivo .GNE y los reproduce para accionar un motor de garaje Genie."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Extrae los códigos de un mando de garaje Genie a un archivo .GNE y los reproduce para accionar un motor de garaje Genie.

![Captura de pantalla de Genie Door Recorder en Flipper Zero](/pack/screens/genie_record.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Autor** | jamisonderek |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/genie_record) |

## Cómo usarla

- Abre `Apps → Sub-GHz → Genie Door Recorder` y configura `Frequency` y `Genie File` en `Config`.
- Selecciona `Learn` para extraer códigos de mandos de garaje Genie en un archivo `.GNE` y luego elige `Send` para reenviarlo al motor.
- Los archivos se guardan en `/ext/apps_data` (`.txt` / `.GNE`), con soporte de GPIO `A7 (pin 2)` para E/S de señal.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/genie_record)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
