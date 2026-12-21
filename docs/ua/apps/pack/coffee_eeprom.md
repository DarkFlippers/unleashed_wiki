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

![Скриншот Coffee EEPROM на Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Автор** | wh00hw |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть EEPROM кавомашини до GPIO Flipper: `SDA` → пін 15 (`C1`), `SCL` → пін 16 (`C0`), `VCC` (`3.3V`) → пін 9, `GND` → пін 18, із двома підтягувальними резисторами `4.7kΩ` (`SDA`→`VCC` і `SCL`→`VCC`).
- Відкрийте `Apps → GPIO → Programmers → Coffee EEPROM`, щоб під час запуску зчитати поточний кредитний баланс.
- Керування: натисніть `Left` для завантаження `.bin`-дампу зі сховища, `Right` для збереження дампу EEPROM `.bin` у `/ext/apps_data/coffee_eeprom/Dump` та утримуйте `OK` для входу в редактор балансу.
- У режимі редагування балансу `Left`/`Right` переміщує курсор розряду, а `Up`/`Down` змінює значення (від `0.01` до `655.35`).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Усі застосунки пакетів](/ua/apps/pack/)
