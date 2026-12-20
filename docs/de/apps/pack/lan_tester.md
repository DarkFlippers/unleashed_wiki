---
title: "[W5500] LAN Tester"
description: "Tragbarer LAN-Tester und Sicherheitsanalysator über W5500: ARP, Ping, TCP-Ping, DHCP, LLDP/CDP, Portscan, SNMP, NTP-Sync, IPMI, TFTP, PXE-Boot/-Download, 802.1X, VLAN sowie Rogue-DHCP-/RA-Erkennung."
pack: extra
category: "GPIO"
appid: "lan_tester"
lastUpdated: false
original: ["https://github.com/dok2d/fz-W5500-lan-analyse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse"]
---
# [W5500] LAN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lan_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tragbarer LAN-Tester und Sicherheitsanalysator über W5500: ARP, Ping, TCP-Ping, DHCP, LLDP/CDP, Portscan, SNMP, NTP-Sync, IPMI, TFTP, PXE-Boot/-Download, 802.1X, VLAN sowie Rogue-DHCP-/RA-Erkennung.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Autor** | Dok2d |
| **Version** | `2.10.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/lan_tester) |

## Verwendung

- Verbinde ein W5500-Ethernet-Modul über SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) und stecke ein RJ45-Netzwerkkabel an.
- Öffne `Apps → GPIO → Testers → [W5500] LAN Tester`, um `Host Info`, `Ping`, `Traceroute`, `Port Scan`, `SNMP GET`, `IPMI Query` oder `Wake-on-LAN` auszuführen.
- Scan-Logs (`.txt`), Mitschnitte (`/ext/apps_data/lan_tester/pcap`) und Einstellungen werden unter `/ext/apps_data/lan_tester/` gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/lan_tester)
- [← Alle Pack-Apps](/de/apps/pack/)
