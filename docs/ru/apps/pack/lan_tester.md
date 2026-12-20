---
title: "[W5500] LAN Tester"
description: "Портативный тестер ЛВС и анализатор безопасности на базе W5500: ARP, ping, TCP ping, DHCP, LLDP/CDP, сканер портов, SNMP, синхронизация NTP, IPMI, TFTP, PXE boot/download, 802.1X, VLAN, обнаружение поддельных DHCP/RA."
pack: extra
category: "GPIO"
appid: "lan_tester"
lastUpdated: false
original: ["https://github.com/dok2d/fz-W5500-lan-analyse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse"]
---
# [W5500] LAN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lan_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Портативный тестер ЛВС и анализатор безопасности на базе W5500: ARP, ping, TCP ping, DHCP, LLDP/CDP, сканер портов, SNMP, синхронизация NTP, IPMI, TFTP, PXE boot/download, 802.1X, VLAN, обнаружение поддельных DHCP/RA.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Автор** | Dok2d |
| **Версия** | `2.10.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/lan_tester) |

## Как пользоваться

- Подключите Ethernet-модуль W5500 по SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) и подсоедините сетевой кабель RJ45.
- Откройте `Apps → GPIO → Testers → [W5500] LAN Tester`, чтобы запускать `Host Info`, `Ping`, `Traceroute`, `Port Scan`, `SNMP GET`, `IPMI Query` или `Wake-on-LAN`.
- Логи сканирования (`.txt`), захваты (`/ext/apps_data/lan_tester/pcap`) и настройки сохраняются в `/ext/apps_data/lan_tester/`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lan_tester)
- [← Все приложения паков](/ru/apps/pack/)
