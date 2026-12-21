---
title: "[J305] Atomic Dice Roller"
description: "Аппаратный генератор истинно случайных бросков кубиков на основе импульсов радиации от внешнего модуля со счётчиком Гейгера J305."
pack: extra
category: "GPIO"
appid: "flipper_atomicdiceroller"
lastUpdated: false
original: ["https://github.com/Ka3u6y6a/flipper-zero-dice", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller"]
---
# [J305] Atomic Dice Roller

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_atomicdiceroller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Аппаратный генератор истинно случайных бросков кубиков на основе импульсов радиации от внешнего модуля со счётчиком Гейгера J305.

![Скриншот [J305] Atomic Dice Roller на Flipper Zero](/pack/screens/flipper_atomicdiceroller.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/flipper_atomicdiceroller.fap` |
| **Автор** | Ka3u6y6a |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/dice_app) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Ka3u6y6a/flipper-zero-dice" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите внешний модуль счётчика Гейгера на трубке J305 к `5V` (контакт 1), `GND` и сигнальному контакту `A7` (контакт 2).
- Откройте `Apps → GPIO → [J305] Atomic Dice Roller`, чтобы бросать истинно случайные кубики, управляемые импульсами радиации.
- Поддерживаются типы `Coin`, `d4`, `d6`, `d8`, `d10`, `d12`, `d20` и `d100`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Ka3u6y6a/flipper-zero-dice)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dice_app)
- [← Все приложения паков](/ru/apps/pack/)
