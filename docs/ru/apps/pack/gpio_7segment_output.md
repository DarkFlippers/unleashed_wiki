---
title: "7-Segment Output"
description: "Управление 7-сегментным индикатором через пины GPIO."
pack: extra
category: "GPIO"
appid: "gpio_7segment_output"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/gpio_7segment"]
---
# 7-Segment Output

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_7segment_output.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Управление 7-сегментным индикатором через пины GPIO.

![Скриншот 7-Segment Output на Flipper Zero](/pack/screens/gpio_7segment_output.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Displays` |
| **Путь на SD** | `/ext/apps/GPIO/Displays/gpio_7segment_output.fap` |
| **Автор** | @jamisonderek |
| **Версия** | `1.3` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/gpio_7segment_output) |

## Как пользоваться

- Подключите 7-сегментный индикатор к выходам GPIO Flipper `A7`, `A6`, `A4`, `B3`, `B2`, `C3` и `C1`, а также `GND`.
- Откройте `Apps → GPIO → Displays → 7-Segment Output` для вывода цифр на индикатор с помощью push-pull сигналов GPIO.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/gpio_7segment)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gpio_7segment_output)
- [← Все приложения паков](/ru/apps/pack/)
