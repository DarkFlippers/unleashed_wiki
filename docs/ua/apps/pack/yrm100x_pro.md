---
title: "YRM100X_PRO"
description: "Інструментарій для читання, запису, клонування та роботи з UHF RFID-мітками."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Інструментарій для читання, запису, клонування та роботи з UHF RFID-мітками.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UHF` |
| **Шлях на SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Автор** | @AlexeySmirnov74 |
| **Версія** | `1.7` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/yrm100x_pro) |

## Як користуватися

- Підключіть UHF RFID-модуль YRM100X до UART Flipper (`TX` 13 / `RX` 14) і 5V (пін 1).
- Відкрийте `Apps → GPIO → UHF → YRM100X_PRO`, налаштуйте `Configure`, а потім запустіть `Read (Single)`, `Read (Multi)`, `Read Full` або `Read Forever`.
- Використовуйте `Get Info Bank on Tag`, `Check TAG Rewritable` і `Saved Dumps` для запису, клонування, блокування або знищення міток; дані зберігаються в `/ext/apps_data/yrm100x_pro/`.

## Примітки пакету

Інструментарій читання, запису, клонування, блокування та знищення (kill) UHF RFID-міток для модуля YRM100X.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Усі застосунки пакетів](/ua/apps/pack/)
