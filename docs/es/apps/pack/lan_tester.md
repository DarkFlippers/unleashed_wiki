---
title: "[W5500] LAN Tester"
description: "Comprobador portátil de redes LAN y analizador de seguridad: ARP, ping, TCP ping, DHCP, LLDP/CDP, escaneo de puertos, SNMP, sincronización NTP, IPMI, TFTP, arranque/descarga PXE, 802.1X, VLAN y detección de DHCP/RA no autorizados mediante W5500."
pack: extra
category: "GPIO"
appid: "lan_tester"
lastUpdated: false
original: ["https://github.com/dok2d/fz-W5500-lan-analyse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse"]
---
# [W5500] LAN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lan_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Comprobador portátil de redes LAN y analizador de seguridad: ARP, ping, TCP ping, DHCP, LLDP/CDP, escaneo de puertos, SNMP, sincronización NTP, IPMI, TFTP, arranque/descarga PXE, 802.1X, VLAN y detección de DHCP/RA no autorizados mediante W5500.

![Captura de pantalla de [W5500] LAN Tester en Flipper Zero](/pack/screens/lan_tester.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Autor** | Dok2d |
| **Versión** | `2.10.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/lan_tester) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/dok2d/fz-W5500-lan-analyse" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo Ethernet W5500 Lite por SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) y enchufa un cable RJ45.
- Abre `Apps → GPIO → Testers → [W5500] LAN Tester`; la cabecera muestra enlace `UP`/`DOWN`, velocidad y dúplex, mientras `Auto Test` ejecuta Link → DHCP → GW Ping → DNS → Internet → LLDP/CDP → ARP (se reinicia al reconectar).
- Herramientas: `Link Info`, `DHCP Analyzer`, `ARP Scanner`, `Ping`/`Continuous Ping` (gráfico RTT), `Ping Sweep`, `DNS`, `Traceroute`, `Port Scan` (Top-20/100/personalizado), `LLDP/CDP`, `mDNS/SSDP`, `SNMP`, `IPMI`, `WOL`.
- Los registros de escaneo (`.txt`), capturas (`/ext/apps_data/lan_tester/pcap`) y ajustes se guardan en `/ext/apps_data/lan_tester/`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/lan_tester)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
