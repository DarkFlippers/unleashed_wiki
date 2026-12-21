---
title: "[W5500] Ethernet"
description: "Тестування Ethernet-з’єднання за допомогою модуля W5500 та Flipper."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестування Ethernet-з’єднання за допомогою модуля W5500 та Flipper.

![Скриншот [W5500] Ethernet на Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Автор** | @karasevia & @arag0re & @xMasterX |
| **Версія** | `1.2` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## Як користуватися

- Підключіть модуль W5500 Lite до GPIO: MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→пін 9, GND→пін 8/11.
- Під'єднайте кабель RJ45 і відкрийте `Apps → GPIO → Testers → [W5500] Ethernet`, щоб задати MAC, отримати DHCP IP і пінгувати хости.
- Конфігурація й логи зберігаються у `.txt`-файлах в `/ext/apps_data/eth_troubleshooter/`.

## Примітки пакету

з виправленнями від arag0re (детальніше у ReadMe) + виправлення SPI та інтерфейсу від @xMasterX.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xMasterX/all-the-plugins)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/eth_troubleshooter)
- [← Усі застосунки пакетів](/ua/apps/pack/)
