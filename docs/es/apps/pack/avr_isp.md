---
title: "AVR Flasher"
description: "Aplicación para flashear microcontroladores AVR."
pack: base
category: "GPIO"
appid: "avr_isp"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer"]
---
# AVR Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/avr_isp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Aplicación para flashear microcontroladores AVR.

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/avr_isp.fap` |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Oficial (OFW)](https://lab.flipper.net/apps/avr_isp) |

## Cómo usarla

- Abre `Apps → GPIO → Programmers → AVR Flasher` y consulta `Wiring` para ver el pinout ISP exacto antes de conectar tu chip AVR.
- Usa `Dump AVR` para hacer una copia de seguridad de la memoria del chip, `Flash AVR` para escribir firmware desde la tarjeta SD o `ISP Programmer` para flashear desde el PC.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/avr_isp)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
