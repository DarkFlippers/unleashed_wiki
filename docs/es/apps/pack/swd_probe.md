---
title: "SWD Probe"
description: "Sonda ARM SWD (Single Wire Debug)."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Sonda ARM SWD (Single Wire Debug).

![Captura de pantalla de SWD Probe en Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Autor** | @g3gg0 & (fixes by @xMasterX) |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/swd_probe) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/g3gg0/flipper-swd_probe" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta `GND` del Flipper a la placa objetivo y acopla dos puntas de prueba a dos pines cualesquiera del cabezal GPIO del Flipper.
- Abre `Apps → GPIO → Programmers → SWD Probe` y toca los pads objetivo hasta que el Flipper pite y muestre el pinout SWD detectado y el registro ID del chip.
- Para automatización, coloca scripts `.swd` en `/sd/swd/` usando comandos como `apscan`, `apselect`, `mem_dump`, `mem_write`, `swd_clock_delay` y `block_size` (`4`–`4096`).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/g3gg0/flipper-swd_probe)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/swd_probe)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
