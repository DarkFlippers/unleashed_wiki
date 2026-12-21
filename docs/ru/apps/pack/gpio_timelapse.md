---
title: "[GPIO] Timelapse"
description: "Интервалометр и пульт спуска затвора для камер, подключённых к GPIO Flipper Zero."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Интервалометр и пульт спуска затвора для камер, подключённых к GPIO Flipper Zero.

![Скриншот [GPIO] Timelapse на Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Автор** | Aurelius Rosenbaum |
| **Версия** | `1.2` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## Как пользоваться

- Подключите 3-контактный спуск затвора камеры (через оптопары, например EL817C) к GPIO Flipper, затем откройте `Apps → GPIO → [GPIO] Timelapse`.
- Задайте интервал кнопками `Up`/`Down` и число кадров кнопками `Left`/`Right` (`0` — бесконечно, `-1` — `BULB`; удержание стрелок меняет шаг на ±10).
- Нажмите `OK` для старта/паузы (задержка 3 секунды), удерживайте `OK` для подсветки, `Back` для сброса и удерживайте `Back` для выхода.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gpio_timelapse)
- [← Все приложения паков](/ru/apps/pack/)
