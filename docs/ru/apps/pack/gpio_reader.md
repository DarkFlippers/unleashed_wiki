---
title: "[GPIO] Reader"
description: "Считывание состояния пинов GPIO и вывод их на экран."
pack: extra
category: "GPIO"
appid: "gpio_reader"
lastUpdated: false
original: ["https://github.com/aureli1c/flipperzero_GPIO_read", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/gpio_pins_reader"]
---
# [GPIO] Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Считывание состояния пинов GPIO и вывод их на экран.

![Скриншот [GPIO] Reader на Flipper Zero](/pack/screens/gpio_reader.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/gpio_reader.fap` |
| **Автор** | @aureli1c |
| **Версия** | `1.3` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/gpio_reader) |

## Как пользоваться

- Подключите тестовые сигналы логики 3.3V и `GND` к контактам разъёма GPIO Flipper (`A7`, `A6`, `A4`, `B3`, `B2`, `C3`, `C1`, `C0`).
- Откройте `Apps → GPIO → [GPIO] Reader`, чтобы в реальном времени видеть высокий/низкий уровень на каждом контакте GPIO.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/aureli1c/flipperzero_GPIO_read)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/gpio_pins_reader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gpio_reader)
- [← Все приложения паков](/ru/apps/pack/)
