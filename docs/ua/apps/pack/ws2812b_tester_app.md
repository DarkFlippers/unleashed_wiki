---
title: "[WS2812B] LED Tester"
description: "Тестер світлодіодів WS2812B для перевірки справності адресних LED-стрічок."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестер світлодіодів WS2812B для перевірки справності адресних LED-стрічок.

![Скриншот [WS2812B] LED Tester на Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Автор** | jamisonderek |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Як користуватися

- Підключіть лінію даних WS2812B до підтримуваного піна GPIO (`A4`, `A6`, `A7`, `B2`, `B3` або `C3`); дотримуйтесь обмежень живлення (3V3 макс. 1200mA, 5V пін 1 макс. 1000mA).
- Відкрийте `Apps → GPIO → Testers → [WS2812B] LED Tester` і виберіть `Test WS2812B`.
- Задайте `LED Pin`, `LED Count`, `LED Pattern`, `LED Brightness` і вмикайте `+5V pin` лише тоді, коли живите світлодіоди від піна 1.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Усі застосунки пакетів](/ua/apps/pack/)
