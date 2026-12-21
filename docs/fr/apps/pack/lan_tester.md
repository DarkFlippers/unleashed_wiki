---
title: "[W5500] LAN Tester"
description: "Testeur LAN portable et analyseur de sécurité via W5500 : ARP, ping, ping TCP, DHCP, LLDP/CDP, scan de ports, SNMP, synchro NTP, IPMI, TFTP, démarrage/téléchargement PXE, 802.1X, VLAN, détection de serveurs DHCP/RA pirates."
pack: extra
category: "GPIO"
appid: "lan_tester"
lastUpdated: false
original: ["https://github.com/dok2d/fz-W5500-lan-analyse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse"]
---
# [W5500] LAN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lan_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Testeur LAN portable et analyseur de sécurité via W5500 : ARP, ping, ping TCP, DHCP, LLDP/CDP, scan de ports, SNMP, synchro NTP, IPMI, TFTP, démarrage/téléchargement PXE, 802.1X, VLAN, détection de serveurs DHCP/RA pirates.

![Capture d'écran de [W5500] LAN Tester sur Flipper Zero](/pack/screens/lan_tester.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Auteur** | Dok2d |
| **Version** | `2.10.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/lan_tester) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/dok2d/fz-W5500-lan-analyse" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un module Ethernet W5500 Lite en SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) et branchez un câble RJ45.
- Ouvrez `Apps → GPIO → Testers → [W5500] LAN Tester` ; l'en-tête affiche le lien `UP`/`DOWN`, le débit et le duplex, tandis que `Auto Test` enchaîne Lien → DHCP → Ping passerelle → DNS → Internet → LLDP/CDP → ARP (relance auto au rebranchement).
- Outils : `Link Info`, `DHCP Analyzer`, `ARP Scanner`, `Ping`/`Continuous Ping` (graphe RTT), `Ping Sweep`, `DNS`, `Traceroute`, `Port Scan` (Top-20/100/perso), `LLDP/CDP`, `mDNS/SSDP`, `SNMP`, `IPMI`, `WOL`.
- Les journaux de scan (`.txt`), captures (`/ext/apps_data/lan_tester/pcap`) et réglages sont enregistrés dans `/ext/apps_data/lan_tester/`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/lan_tester)
- [← Toutes les applications des packs](/fr/apps/pack/)
