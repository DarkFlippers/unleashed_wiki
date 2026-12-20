---
title: "[YRM100] UHF RFID"
description: "Використовує модуль YRM100 для роботи з UHF RFID."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Використовує модуль YRM100 для роботи з UHF RFID.

![Скриншот [YRM100] UHF RFID на Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UHF` |
| **Шлях на SD** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Автор** | @frux-c |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Як користуватися

- Підключіть UHF RFID-модуль YRM100 до UART Flipper (`TX` 13 / `RX` 14), 5V (пін 1) і `A7` (пін 2).
- Відкрийте `Apps → GPIO → UHF → [YRM100] UHF RFID` і виберіть `Read Tag` або `Saved`, щоб переглянути банки EPC, TID і USER.
- Використовуйте `Write` (`Write EPC`, `Write User` тощо) та налаштовуйте `Baudrate`, `Power(DBM)` і `Region` у параметрах модуля.

## Примітки пакету

В розробці (WIP) -> (+додано іконку від @xMasterX).

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/frux-c/uhf_rfid)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Усі застосунки пакетів](/ua/apps/pack/)
