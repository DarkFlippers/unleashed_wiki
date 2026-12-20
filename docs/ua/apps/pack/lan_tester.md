---
title: "[W5500] LAN Tester"
description: "Портативний LAN-тестер та аналізатор безпеки через W5500: ARP, ping, TCP ping, DHCP, LLDP/CDP, сканування портів, SNMP, синхронізація NTP, IPMI, TFTP, PXE-завантаження, 802.1X, VLAN, виявлення підроблених DHCP/RA."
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

Портативний LAN-тестер та аналізатор безпеки через W5500: ARP, ping, TCP ping, DHCP, LLDP/CDP, сканування портів, SNMP, синхронізація NTP, IPMI, TFTP, PXE-завантаження, 802.1X, VLAN, виявлення підроблених DHCP/RA.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/lan_tester.fap` |
| **Автор** | Dok2d |
| **Версія** | `2.10.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/lan_tester) |

## Як користуватися

- Підключіть Ethernet-модуль W5500 через SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) і приєднайте мережевий кабель RJ45.
- Відкрийте `Apps → GPIO → Testers → [W5500] LAN Tester`, щоб запускати `Host Info`, `Ping`, `Traceroute`, `Port Scan`, `SNMP GET`, `IPMI Query` або `Wake-on-LAN`.
- Логи сканування (`.txt`), захоплення (`/ext/apps_data/lan_tester/pcap`) і налаштування зберігаються у `/ext/apps_data/lan_tester/`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lan_tester)
- [← Усі застосунки пакетів](/ua/apps/pack/)
