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

- Підключіть UHF-зчитувач ThingMagic M6E Nano, M7E Hecto або YRM1000 до UART Flipper (`TX` 13 / `RX` 14) і 5V (пін 1).
- Відкрийте `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, змініть параметри в `Configure` і виберіть `Read` для інвентаризації міток.
- Використовуйте `Saved`, щоб переглядати `Tag Data`, виконувати `Write`, `Lock`, `Kill`, `Rename` або `Delete`; збережені EPC лежать у `/ext/apps_data/simultaneous_rfid_reader/`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Усі застосунки пакетів](/ua/apps/pack/)
