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

- Connectez un module Ethernet W5500 en SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) et branchez un câble réseau RJ45.
- Ouvrez `Apps → GPIO → Testers → [W5500] LAN Tester` pour lancer `Host Info`, `Ping`, `Traceroute`, `Port Scan`, `SNMP GET`, `IPMI Query` ou `Wake-on-LAN`.
- Les journaux de scan (`.txt`), captures (`/ext/apps_data/lan_tester/pcap`) et paramètres sont sauvegardés dans `/ext/apps_data/lan_tester/`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/lan_tester)
- [← Toutes les applications des packs](/fr/apps/pack/)
