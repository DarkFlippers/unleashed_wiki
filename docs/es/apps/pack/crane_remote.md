---
title: "Telecrane Control"
description: "Envía tramas forjadas a mandos de grúa 2FSK estilo Telecrane (848.93/850.92 MHz)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Envía tramas forjadas a mandos de grúa 2FSK estilo Telecrane (848.93/850.92 MHz).

![Captura de pantalla de Telecrane Control en Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Autor** | nmatt0 |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Telecrane Control` y elige `Sniff RC` (salta canales para capturar el número de serie de un mando real), `New RC from Serial` o `My RCs`.
- El formato de serie es `C` + nibble hexadecimal de canal (`C0`–`CF`) + 6 dígitos decimales para 3 bytes de ID (p. ej., `C8123456` = ch8); `ch8` (`848.934 MHz`) y `ch9` (`850.918 MHz`) están verificados al aire (pasos de `1.9843 MHz`).
- En `My RCs`, mantén `OK` sobre un comando (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) para transmisión 2FSK pulsando para hablar; al soltar envía una breve cola inactiva (salvo `STOP`).
- Los mandos guardados persisten en `/ext/apps_data/crane_remote` junto con trazas `debug.log` por sesión; admite `5V GPIO` (pin 1) para módulos RF externos.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/nmatt0/telecrane-contol)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
