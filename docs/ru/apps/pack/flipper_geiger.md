---
title: "[J305] Geiger Counter"
description: "Работает со счётчиком Гейгера J305 на внешней плате."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Работает со счётчиком Гейгера J305 на внешней плате.

![Скриншот [J305] Geiger Counter на Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Автор** | @nmrr |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Как пользоваться

- Подключите внешнюю плату счётчика Гейгера J305 к `5V` (контакт 1), `GND` и импульсному входу `A7` (контакт 2).
- Откройте `Apps → GPIO → Sensors → [J305] Geiger Counter` для просмотра текущих показаний; логи с метками времени сохраняются как `/ext/geiger-*.csv`.

## Заметки пака

Работает с внешним модулем!

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/nmrr/flipperzero-geigercounter)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Все приложения паков](/ru/apps/pack/)
