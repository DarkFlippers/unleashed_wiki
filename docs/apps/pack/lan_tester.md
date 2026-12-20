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

- Connect a W5500 Ethernet module over SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) and attach an RJ45 network cable.
- Open `Apps → GPIO → Testers → [W5500] LAN Tester` to run `Host Info`, `Ping`, `Traceroute`, `Port Scan`, `SNMP GET`, `IPMI Query`, or `Wake-on-LAN`.
- Scan logs (`.txt`), captures (`/ext/apps_data/lan_tester/pcap`), and settings are saved under `/ext/apps_data/lan_tester/`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/lan_tester)
- [← All Pack Apps](/apps/pack/)
