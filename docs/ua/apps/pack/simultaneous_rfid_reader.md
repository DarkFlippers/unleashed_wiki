---
title: "Simultaneous UHF RFID Reader"
description: "Багатоканальний UHF RFID-зчитувач із підтримкою модулів M6E Nano, M7E Hecto та серії YRM1000. Читання до 150 UHF-міток за секунду (зі зчитувачами ThingMagic)."
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Багатоканальний UHF RFID-зчитувач із підтримкою модулів M6E Nano, M7E Hecto та серії YRM1000. Читання до 150 UHF-міток за секунду (зі зчитувачами ThingMagic).

![Скриншот Simultaneous UHF RFID Reader на Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UHF` |
| **Шлях на SD** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Автор** | @RileyHaffner |
| **Версія** | `1.1.2` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть UHF-зчитувач M6E Nano, M7E Hecto або YRM1000 до UART Flipper (`TX` пін 13 / `RX` пін 14) і `5V` (`pin 1`).
- Відкрийте `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, налаштуйте `Configure` і запустіть `Read` (M6E/M7E зчитують до 150 міток/с і перебирають кілька міток одночасно).
- Переглядайте прокручувані банки пам'яті EPC, TID, User і Reserved або керуйте мітками в `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- Збережені мітки зберігаються у `/ext/apps_data/simultaneous_rfid_reader/`; запис у TID не вдається на заблокованих мітках, а lock/kill обмежені на M6E/M7E.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Усі застосунки пакетів](/ua/apps/pack/)
