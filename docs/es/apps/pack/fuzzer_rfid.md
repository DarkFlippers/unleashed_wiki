---
title: "RFID Fuzzer"
description: "Fuzzer para lectores LF RFID."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Fuzzer para lectores LF RFID.

![Captura de pantalla de RFID Fuzzer en Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | RFID |
| **Ruta en SD** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Autor** | gid9798 xMasterX |
| **Versión** | `1.8` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → RFID → RFID Fuzzer`; elige un protocolo `125 kHz` (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Elige `Default Values`, `Load UIDs from file` (`.txt` en `/ext/rfidfuzzer`), `Load file` (iteración de bytes de clave FlipperFormat) o `BFCustomer ID` (fuerza bruta de un byte).
- Ajusta Time Delay (`TD`) y Emulation Time (`EmT`) entre `0.00`–`8.00s` (pulsación corta `±0.01s`, larga `±0.10s`); controla el hardware RFID directamente, por lo que tiempos muy bajos pueden impedir que el lector detecte el campo.

## Notas del paquete

original de Ganapati y xMasterX.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/rfid/fuzzer)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
