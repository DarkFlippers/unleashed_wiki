---
title: "[W5500] LAN Tester"
description: "Prijenosni LAN tester i sigurnosni analizator: ARP, ping, TCP ping, DHCP, LLDP/CDP, skeniranje portova, SNMP, NTP sinkronizacija, IPMI, TFTP, PXE boot/preuzimanje, 802.1X, VLAN, otkrivanje lažnog DHCP/RA putem W5500."
pack: extra
category: "GPIO"
appid: "lan_tester"
lastUpdated: false
original: ["https://github.com/dok2d/fz-W5500-lan-analyse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse"]
---
# [W5500] LAN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lan_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Prijenosni LAN tester i sigurnosni analizator: ARP, ping, TCP ping, DHCP, LLDP/CDP, skeniranje portova, SNMP, NTP sinkronizacija, IPMI, TFTP, PXE boot/preuzimanje, 802.1X, VLAN, otkrivanje lažnog DHCP/RA putem W5500.

![Snimka zaslona aplikacije [W5500] LAN Tester na Flipper Zero](/pack/screens/lan_tester.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Autor** | Dok2d |
| **Verzija** | `2.10.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/lan_tester) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/dok2d/fz-W5500-lan-analyse" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite W5500 Lite Ethernet modul putem SPI-a (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) i priključite RJ45 kabel.
- Otvorite `Apps → GPIO → Testers → [W5500] LAN Tester`; zaglavlje prikazuje status veze `UP`/`DOWN`, brzinu i duplex, dok `Auto Test` pokreće Link → DHCP → GW Ping → DNS → Internet → LLDP/CDP → ARP (automatski ponavlja pri ponovnom spajanju).
- Alati: `Link Info`, `DHCP Analyzer`, `ARP Scanner`, `Ping`/`Continuous Ping` (RTT graf), `Ping Sweep`, `DNS`, `Traceroute`, `Port Scan` (Top-20/100/prilagođeno), `LLDP/CDP`, `mDNS/SSDP`, `SNMP`, `IPMI`, `WOL`.
- Zapisi skeniranja (`.txt`), snimke (`/ext/apps_data/lan_tester/pcap`) i postavke spremaju se u `/ext/apps_data/lan_tester/`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Flipper Lab katalog](https://lab.flipper.net/apps/lan_tester)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
