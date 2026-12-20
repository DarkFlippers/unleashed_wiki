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

- Conecta un módulo RFID UHF YRM100 al UART del Flipper (`TX` 13 / `RX` 14), 5V (pin 1) y `A7` (pin 2).
- Abre `Apps → GPIO → UHF → [YRM100] UHF RFID` y elige `Read Tag` o `Saved` para inspeccionar los bancos EPC, TID y USER.
- Usa `Write` (`Write EPC`, `Write User`, etc.) y ajusta `Baudrate`, `Power(DBM)` y `Region` en los ajustes del módulo.

## Notas del paquete

En desarrollo -> (+Icono añadido por @xMasterX).

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/frux-c/uhf_rfid)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
