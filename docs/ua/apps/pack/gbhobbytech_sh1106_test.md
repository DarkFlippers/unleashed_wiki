---
title: "SH1106 Test"
description: "Діагностичний інструмент для OLED-дисплеїв SH1106 128x64 I2C."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Діагностичний інструмент для OLED-дисплеїв SH1106 128x64 I2C.

![Скриншот SH1106 Test на Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Displays` |
| **Шлях на SD** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Автор** | gbhobbytech |
| **Версія** | `0.5` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть I2C OLED-дисплей SH1106 128×64 до `GND` (пін 18), `3.3V` (пін 9), `SCL` `C0` (пін 16) і `SDA` `C1` (пін 15); тримайте лінії даних I2C на рівні `3.3V` (уникайте `5V`, якщо це не потрібно лише для VCC).
- Відкрийте `Apps → GPIO → Displays → SH1106 Test`, щоб запустити I2C-сканер/автовизначення, тест FPS, панель Clock + Status Board (батарея/дата/ім'я пристрою, з урахуванням жовтої смуги) та шаблони перевірки битих пікселів/сітки/колірних зон.
- Налаштуйте контраст (`0`–`255`), інверсію, віддзеркалення H/V, примусове ввімкнення всіх пікселів, живлення, режим mono/yellow-bar або 8-швидкісну апаратну прокрутку по горизонталі/діагоналі; зберігається у `/ext/apps_data/gbhobbytech_sh1106_test`.

## Примітки пакету

Діагностика I2C OLED SH1106 128x64 — годинник/панель стану, тестові шаблони, I2C-сканер, бенчмарк FPS і програмна прокрутка (порт SSD1306 Test від martin bogomolni).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/gbhobbytech/ssd1306_test)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Усі застосунки пакетів](/ua/apps/pack/)
