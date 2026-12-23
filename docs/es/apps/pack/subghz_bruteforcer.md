---
title: "Sub-GHz Bruteforcer"
description: "Herramienta Sub-GHz BruteForcer del firmware Unleashed."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Herramienta Sub-GHz BruteForcer del firmware Unleashed.

![Captura de pantalla de Sub-GHz Bruteforcer en Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Autor** | @derskythe & xMasterX |
| **Versión** | `4.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Sub-GHz Bruteforcer`, elige protocolo/frecuencia con `Up`/`Down` (por defecto `CAME 12bit 433MHz`, o `BF existing dump` al final para iterar 1–2 bytes de tu propio archivo `.sub`), ajusta las repeticiones por protocolo con `Left`/`Right` y pulsa `OK`.
- En la pantalla de ataque (en pausa): `OK` inicia/detiene, `Left`/`Right` avanza `-1`/`+1` (mantén para `-50`/`+50`), `Down` reenvía el código actual, una pulsación corta de `Up` (`Save`) guarda un archivo `.sub` en `/ext/subghz` y **mantener `Up`** abre el menú **Extra Settings**.
- En **Extra Settings** (mantén `Up` en pausa), cambia los valores con `Left`/`Right` y pulsa `OK` en `Show Extra` para mostrar todas las opciones por protocolo (se guardan automáticamente al pulsar `Back` en `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`):
- `TimeDelay` (`0`–`255` ms, por defecto `6`): pausa entre códigos transmitidos (menor es más rápido, mayor ayuda con receptores lentos); `Repeats` (`1`–`100`): transmisiones por código (sincronizado con `Left`/`Right` en la lista principal).
- `Te` (`100`–`600` µs, visible en protocolos con `TE` como Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 o archivos `.sub` cargados con `TE`): sobrescribe la temporización base del pulso para osciladores desviados; `PT2262Code` (solo PT2262: `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`): selecciona el código de botón/apertura añadido tras los 8 interruptores DIP.

## Notas del paquete

original de Ganapati y xMasterX.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/subghz/bruteforce)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/derskythe/flipperzero-subbrute)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
