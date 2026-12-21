---
title: "NFC Comparator"
description: "Herramienta para comprobar si una tarjeta NFC física coincide con una copia digital guardada."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Herramienta para comprobar si una tarjeta NFC física coincide con una copia digital guardada.

![Captura de pantalla de NFC Comparator en Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Autor** | acegoal07 |
| **Versión** | `2.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → NFC Comparator` y elige `Compare Tools` o `Finder Tools`.
- Usa `Select NFC Card` para elegir un archivo `.nfc` de `/ext/nfc`, luego ejecuta `Start Physical` (comprueba UID, longitud de UID y protocolo) o `Start Digital` (compara también los datos NFC).
- Usa `Finder Tools` para localizar archivos `.nfc` guardados que coincidan con una tarjeta física escaneada o detectar duplicados digitales (incluidas coincidencias parciales con mismo UID y >80 % de datos iguales).
- Abre `Settings` para alternar `Recursive Search` (activada por defecto) y escanear subcarpetas dentro de `/ext/nfc`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
