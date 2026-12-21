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

![[W5500] LAN Tester-Screenshot auf dem Flipper Zero](/pack/screens/lan_tester.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/dok2d/fz-W5500-lan-analyse" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein W5500-Lite-Ethernet-Modul über SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) und stecke ein RJ45-Kabel ein.
- Öffne `Apps → GPIO → Testers → [W5500] LAN Tester`; die Kopfzeile zeigt Link `UP`/`DOWN`, Geschwindigkeit und Duplex, während `Auto Test` Link → DHCP → GW Ping → DNS → Internet → LLDP/CDP → ARP prüft (startet bei erneutem Einstecken automatisch neu).
- Tools: `Link Info`, `DHCP Analyzer`, `ARP Scanner`, `Ping`/`Continuous Ping` (RTT-Graph), `Ping Sweep`, `DNS`, `Traceroute`, `Port Scan` (Top-20/100/benutzerdefiniert), `LLDP/CDP`, `mDNS/SSDP`, `SNMP`, `IPMI`, `WOL`.
- Scan-Logs (`.txt`), Mitschnitte (`/ext/apps_data/lan_tester/pcap`) und Einstellungen werden unter `/ext/apps_data/lan_tester/` gespeichert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/lan_tester)
- [← Alle Pack-Apps](/de/apps/pack/)
