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

![Скриншот [W5500] LAN Tester на Flipper Zero](/pack/screens/lan_tester.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/dok2d/fz-W5500-lan-analyse" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть Ethernet-модуль W5500 Lite через SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) і вставте кабель RJ45.
- Відкрийте `Apps → GPIO → Testers → [W5500] LAN Tester`; у заголовку відображаються стан лінку `UP`/`DOWN`, швидкість і дуплекс, а `Auto Test` виконує Link → DHCP → GW Ping → DNS → Internet → LLDP/CDP → ARP (автоперезапуск при перепідключенні кабелю).
- Інструменти: `Link Info`, `DHCP Analyzer`, `ARP Scanner`, `Ping`/`Continuous Ping` (графік RTT), `Ping Sweep`, `DNS`, `Traceroute`, `Port Scan` (Top-20/100/власний), `LLDP/CDP`, `mDNS/SSDP`, `SNMP`, `IPMI`, `WOL`.
- Логи сканування (`.txt`), захоплення (`/ext/apps_data/lan_tester/pcap`) та налаштування зберігаються у `/ext/apps_data/lan_tester/`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/dok2d/fz-W5500-lan-analyse)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/w5500_lan_analyse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lan_tester)
- [← Усі застосунки пакетів](/ua/apps/pack/)
