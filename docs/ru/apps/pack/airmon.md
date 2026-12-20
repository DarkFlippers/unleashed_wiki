---
title: "[PMSx003] Airmon"
description: "Чтение показаний датчиков качества воздуха Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Чтение показаний датчиков качества воздуха Plantower PMSx003.

![Скриншот [PMSx003] Airmon на Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Автор** | 3cky |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/airmon) |

## Как пользоваться

- Подключите датчик Plantower PMS5003/PMS7003/PMS9003: контакт 1 Flipper (5V) → 5V, контакт 11 → GND, контакт 13 (TX) → RX датчика, контакт 14 (RX) → TX датчика.
- Откройте `Apps → GPIO → Sensors → [PMSx003] Airmon`, чтобы подать 5V на GPIO и отслеживать показатели качества воздуха по UART в реальном времени.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/3cky/flipperzero-airmon)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Все приложения паков](/ru/apps/pack/)
