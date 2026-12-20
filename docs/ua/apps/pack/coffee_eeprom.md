---
title: "Coffee EEPROM"
description: "Читання та редагування мікросхем пам’яті EEPROM сумісних еспресо- та кавомашин через GPIO."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Читання та редагування мікросхем пам’яті EEPROM сумісних еспресо- та кавомашин через GPIO.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Автор** | wh00hw |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть мікросхему EEPROM кавомашини до I2C-пінів Flipper (`C0` SCL / `C1` SDA).
- Відкрийте `Apps → GPIO → Programmers → Coffee EEPROM`, щоб зчитувати, редагувати та записувати вміст мікросхеми.
- Дампи EEPROM у форматі `.bin` зберігаються у `/ext/apps_data/coffee_eeprom/Dump`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Усі застосунки пакетів](/ua/apps/pack/)
