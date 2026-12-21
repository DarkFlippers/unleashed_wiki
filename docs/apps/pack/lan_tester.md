---
title: "[W5500] LAN Tester"
description: "Portable LAN tester & security analyzer: ARP, ping, TCP ping, DHCP, LLDP/CDP, port scan, SNMP, NTP sync, IPMI, TFTP, PXE boot/download, 802.1X, VLAN, rogue DHCP/RA detection via W5500."
pack: extra
category: "GPIO"
appid: "lan_tester"
lastUpdated: false
original: ["https://github.com/dok2d/fz-W5500-lan-analyse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse"]
---
# [W5500] LAN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lan_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Portable LAN tester & security analyzer: ARP, ping, TCP ping, DHCP, LLDP/CDP, port scan, SNMP, NTP sync, IPMI, TFTP, PXE boot/download, 802.1X, VLAN, rogue DHCP/RA detection via W5500.

![[W5500] LAN Tester screenshot on Flipper Zero](/pack/screens/lan_tester.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Author** | Dok2d |
| **Version** | `2.10.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/lan_tester) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/dok2d/fz-W5500-lan-analyse" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect a W5500 Lite Ethernet module over SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) and plug in an RJ45 cable.
- Open `Apps → GPIO → Testers → [W5500] LAN Tester`; header shows link `UP`/`DOWN`, speed, and duplex, while `Auto Test` runs Link → DHCP → GW Ping → DNS → Internet → LLDP/CDP → ARP (auto-cycles on replug).
- Tools: `Link Info`, `DHCP Analyzer`, `ARP Scanner`, `Ping`/`Continuous Ping` (RTT graph), `Ping Sweep`, `DNS`, `Traceroute`, `Port Scan` (Top-20/100/custom), `LLDP/CDP`, `mDNS/SSDP`, `SNMP`, `IPMI`, `WOL`.
- Scan logs (`.txt`), captures (`/ext/apps_data/lan_tester/pcap`), and settings save under `/ext/apps_data/lan_tester/`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/lan_tester)
- [← All Pack Apps](/apps/pack/)
