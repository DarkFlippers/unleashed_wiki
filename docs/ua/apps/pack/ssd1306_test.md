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

![Скриншот SSD1306 Test на Flipper Zero](/pack/screens/ssd1306_test.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть OLED-дисплей SSD1306: `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (тримайте I2C-лінії сумісними з 3.3V).
- Відкрийте `Apps → GPIO → Displays → SSD1306 Test` для автовизначення I2C-адреси та запуску діагностики або живої панелі Clock + Status Board.
- Перевіряйте пікселі та розмітку за шаблонами (білий/чорний, шахівниця, лінії, рамка, колірна зона, заповнення сторінок, градієнт, фігури/текст) і 8-швидкісною апаратною прокруткою.
- Налаштовуйте контраст (`0`–`255`), команди інверсії/віддзеркалення/живлення або перемикайте режим mono проти yellow-bar; стан зберігається в `/ext/apps_data/ssd1306_test`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/martinbogo/ssd1306_test)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ssd1306_test)
- [← Усі застосунки пакетів](/ua/apps/pack/)
