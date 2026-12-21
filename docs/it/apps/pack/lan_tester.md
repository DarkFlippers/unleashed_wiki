---
title: "[W5500] LAN Tester"
description: "Tester LAN portatile e analizzatore di sicurezza via W5500: ARP, ping, TCP ping, DHCP, LLDP/CDP, port scan, SNMP, sincronizzazione NTP, IPMI, TFTP, avvio/download PXE, 802.1X, VLAN, rilevamento DHCP/RA non autorizzati."
pack: extra
category: "GPIO"
appid: "lan_tester"
lastUpdated: false
original: ["https://github.com/dok2d/fz-W5500-lan-analyse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse"]
---
# [W5500] LAN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lan_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tester LAN portatile e analizzatore di sicurezza via W5500: ARP, ping, TCP ping, DHCP, LLDP/CDP, port scan, SNMP, sincronizzazione NTP, IPMI, TFTP, avvio/download PXE, 802.1X, VLAN, rilevamento DHCP/RA non autorizzati.

![Screenshot di [W5500] LAN Tester su Flipper Zero](/pack/screens/lan_tester.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Autore** | Dok2d |
| **Versione** | `2.10.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/lan_tester) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/dok2d/fz-W5500-lan-analyse" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo Ethernet W5500 Lite via SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) e inserisci un cavo RJ45.
- Apri `Apps → GPIO → Testers → [W5500] LAN Tester`: l'intestazione mostra stato link `UP`/`DOWN`, velocità e duplex, mentre `Auto Test` esegue Link → DHCP → GW Ping → DNS → Internet → LLDP/CDP → ARP (si riavvia al ricollegamento).
- Strumenti: `Link Info`, `DHCP Analyzer`, `ARP Scanner`, `Ping`/`Continuous Ping` (grafico RTT), `Ping Sweep`, `DNS`, `Traceroute`, `Port Scan` (Top-20/100/personalizzato), `LLDP/CDP`, `mDNS/SSDP`, `SNMP`, `IPMI`, `WOL`.
- I log di scansione (`.txt`), le catture (`/ext/apps_data/lan_tester/pcap`) e le impostazioni vengono salvati in `/ext/apps_data/lan_tester/`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/lan_tester)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
