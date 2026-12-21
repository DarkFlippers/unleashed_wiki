---
title: "iButton Fuzzer"
description: "Fuzzer para lectores iButton."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Fuzzer para lectores iButton.

![Captura de pantalla de iButton Fuzzer en Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | iButton |
| **Ruta en SD** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Autor** | gid9798 xMasterX |
| **Versión** | `1.8` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → iButton → iButton Fuzzer` y elige un protocolo (`DS1990` Dallas, `Metakom` o `Cyfral`).
- Selecciona un modo de ataque: `Default Values` (lista integrada), `Load UIDs from file` (`.txt` personalizado en `/ext/ibtnfuzzer`), `Load file` (iteración de bytes de llave FlipperFormat) o `BFCustomer ID` (fuerza bruta de un byte).
- Ajusta Time Delay (`TD`) y Emulation Time (`EmT`) de `0.00` a `8.00s` (pulsación corta `±0.01s`, larga `±0.10s`; `0.00` usa el retardo mínimo no nulo) mientras apoyas los contactos en el lector.

## Notas del paquete

original de xMasterX.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/ibutton/fuzzer)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
