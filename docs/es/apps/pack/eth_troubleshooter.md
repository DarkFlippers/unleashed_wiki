---
title: "[W5500] Ethernet"
description: "Comprueba tu conexión Ethernet con un módulo W5500 y Flipper."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Comprueba tu conexión Ethernet con un módulo W5500 y Flipper.

![Captura de pantalla de [W5500] Ethernet en Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Autor** | @karasevia & @arag0re & @xMasterX |
| **Versión** | `1.2` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## Cómo usarla

- Conecta un módulo W5500 Lite al GPIO: MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→pin 9, GND→pin 8/11.
- Conecta un cable RJ45 y abre `Apps → GPIO → Testers → [W5500] Ethernet` para configurar la MAC, pedir una IP por DHCP y hacer ping a equipos.
- La configuración y los registros se guardan como archivos `.txt` en `/ext/apps_data/eth_troubleshooter/`.

## Notas del paquete

con correcciones de arag0re, consulta más detalles en el ReadMe + correcciones de SPI e interfaz por @xMasterX.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xMasterX/all-the-plugins)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/eth_troubleshooter)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
