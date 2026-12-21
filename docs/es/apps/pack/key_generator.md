---
title: "EM4100 Key generator"
description: "Genera listas de claves EM4100 a partir de un archivo de llave RFID seleccionado para la aplicación RFID Fuzzer."
pack: extra
category: "RFID"
appid: "key_generator"
lastUpdated: false
original: ["https://github.com/Milk-Cool/fz-em4100-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator"]
---
# EM4100 Key generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/key_generator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Genera listas de claves EM4100 a partir de un archivo de llave RFID seleccionado para la aplicación RFID Fuzzer.

![Captura de pantalla de EM4100 Key generator en Flipper Zero](/pack/screens/key_generator.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | RFID |
| **Ruta en SD** | `/ext/apps/RFID/key_generator.fap` |
| **Autor** | @Milk-Cool |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/key_generator) |

## Cómo usarla

- Abre `Apps → RFID → EM4100 Key generator` y selecciona un archivo de llave EM4100 `.rfid` existente en `/ext/lfrfid`.
- Genera la lista de llaves derivadas, guardada en `/ext/rfidfuzzer/generated.txt` para usarla con la app RFID Fuzzer.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Milk-Cool/fz-em4100-generator)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/key_generator)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
