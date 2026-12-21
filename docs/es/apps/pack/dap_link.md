---
title: "DAP Link"
description: "Permite usar el Flipper como sonda de depuración para dispositivos ARM; implementa el protocolo CMSIS-DAP."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Permite usar el Flipper como sonda de depuración para dispositivos ARM; implementa el protocolo CMSIS-DAP.

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Oficial (OFW)](https://lab.flipper.net/apps/dap_link) |

## Cómo usarla

- Abre `Apps → GPIO → Programmers → DAP Link` y consulta `Help and Pinout` para cablear tu objetivo ARM por SWD/JTAG y UART opcional.
- Configura `SWC SWD Pins`, `UART Pins` o `Swap TX RX` según las conexiones de tu placa.
- Conecta el Flipper al ordenador por USB para usarlo como sonda de depuración CMSIS-DAP v1/v2 y puente USB-UART.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/dap_link)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
