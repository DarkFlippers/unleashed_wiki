---
title: "[WS2812B] LED Tester"
description: "Тестер адресных светодиодов WS2812B для проверки их исправности."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестер адресных светодиодов WS2812B для проверки их исправности.

![Скриншот [WS2812B] LED Tester на Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Автор** | jamisonderek |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Как пользоваться

- Подключите линию данных WS2812B к поддерживаемому контакту GPIO (`A4`, `A6`, `A7`, `B2`, `B3` или `C3`); соблюдайте лимиты питания (3V3 макс. 1200 мА, 5V контакт 1 макс. 1000 мА).
- Откройте `Apps → GPIO → Testers → [WS2812B] LED Tester` и выберите `Test WS2812B`.
- Задайте `LED Pin`, `LED Count`, `LED Pattern`, `LED Brightness` и включайте `+5V pin` только при питании светодиодов от контакта 1.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Все приложения паков](/ru/apps/pack/)
