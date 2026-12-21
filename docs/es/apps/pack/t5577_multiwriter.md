---
title: "T5577 MultiWriter"
description: "Escribe hasta tres claves EM4100 en una sola etiqueta T5577, verifícalas leyéndolas de nuevo y bloquea la etiqueta."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Escribe hasta tres claves EM4100 en una sola etiqueta T5577, verifícalas leyéndolas de nuevo y bloquea la etiqueta.

![Captura de pantalla de T5577 MultiWriter en Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | RFID |
| **Ruta en SD** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Autor** | @Leptopt1los & (improved by @mishamyte) |
| **Versión** | `0.3` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## Cómo usarla

- Abre `Apps → RFID → T5577 MultiWriter` y usa `Write first key`, `Write second key` y `Write third key` para grabar hasta tres llaves EM4100 `.rfid` en una sola T5577.
- Ejecuta `Check tag` para verificar los bloques escritos y `Test tag` para contar 50 tramas y confirmar que todas las llaves programadas se emiten.
- Gestiona la protección por contraseña con `Password`, `Lock tag` y `Unlock tag` (nota: los lectores que exigen tramas idénticas consecutivas rechazarán etiquetas multillave).

## Notas del paquete

Escrituras verificadas, comprobación de etiqueta, prueba de lector y contraseña por mishamyte.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Leptopt1los/t5577_multiwriter)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/t5577_multiwriter)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
