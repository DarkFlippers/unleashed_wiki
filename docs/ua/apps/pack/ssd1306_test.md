---
title: "SSD1306 Test"
description: "Діагностичний інструмент для OLED-дисплеїв SSD1306 I2C (128x64, версії з жовтою смугою та монохромні)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Діагностичний інструмент для OLED-дисплеїв SSD1306 I2C (128x64, версії з жовтою смугою та монохромні).

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Displays` |
| **Шлях на SD** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Автор** | martin bogomolni |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/ssd1306_test) |

## Як користуватися

- Підключіть I2C OLED-дисплей SSD1306 128x64 (монохромний або з жовтою смугою) до I2C-пінів Flipper (`C0` SCL / `C1` SDA).
- Відкрийте `Apps → GPIO → Displays → SSD1306 Test`, щоб запускати діагностичні екрани та перевіряти виведення на OLED.
- Стан застосунку зберігається у `/ext/apps_data/ssd1306_test`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/martinbogo/ssd1306_test)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ssd1306_test)
- [← Усі застосунки пакетів](/ua/apps/pack/)
