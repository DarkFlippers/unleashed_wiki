---
title: "T5577 Raw Writer"
description: "Escribe bloques de configuración y datos en bruto directamente en etiquetas RFID T5577 de 125 kHz."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Escribe bloques de configuración y datos en bruto directamente en etiquetas RFID T5577 de 125 kHz.

![Captura de pantalla de T5577 Raw Writer en Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | RFID |
| **Ruta en SD** | `/ext/apps/RFID/t5577_writer.fap` |
| **Autor** | Torron |
| **Versión** | `1.2` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/t5577_writer) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → RFID → T5577 Raw Writer` y elige `Config` para fijar modulación, reloj RF, número de bloques y datos, o `Load` para cargar un archivo `.t5577`.
- Apoya una etiqueta T5577 de 125 kHz contra la parte trasera del Flipper y selecciona `Write`, o elige `Save` para guardar la configuración.
- Nota: la configuración `.t5577` se lee únicamente de los datos del Bloque 0; editar etiquetas de texto (`Modulation`, `RF Clock`, `Number of User Blocks`) en el archivo no tiene efecto.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/zinongli/T5577_Raw_Writer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/t5577_writer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
