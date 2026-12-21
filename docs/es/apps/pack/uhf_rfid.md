---
title: "[YRM100] UHF RFID"
description: "Aprovecha el módulo YRM100 para habilitar funciones de UHF RFID."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Aprovecha el módulo YRM100 para habilitar funciones de UHF RFID.

![Captura de pantalla de [YRM100] UHF RFID en Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `UHF` |
| **Ruta en SD** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Autor** | @frux-c |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/frux-c/uhf_rfid" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo UHF YRM100 al UART del Flipper (`TX` pin 13 / `RX` pin 14), `5V` (`pin 1`) y `A7` (`pin 2`).
- Abre `Apps → GPIO → UHF → [YRM100] UHF RFID` y ejecuta lecturas individuales o multietiqueta (vista de lista) para inspeccionar memoria EPC, TID, USER y RFU desbloqueada (banco 00).
- Inspecciona volcados en `Saved`, escribe bancos EPC, USER o RFU opcional (TID no puede escribirse si está bloqueado) y configura `Baudrate`, `Power(DBM)`, `Region` y salto de frecuencia.

## Notas del paquete

En desarrollo -> (+Icono añadido por @xMasterX).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/frux-c/uhf_rfid)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
