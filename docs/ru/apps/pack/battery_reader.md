---
title: "I2C BMS Reader"
description: "Сервисный инструмент и считыватель SBS-аккумуляторов на контроллерах TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Сервисный инструмент и считыватель SBS-аккумуляторов на контроллерах TI BQ30/BQ40.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Автор** | gazirov |
| **Версия** | `0.4.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите интерфейс SMBus/I2C умного аккумулятора TI BQ30/BQ40 к Flipper: `C0` (контакт 16, SCL), `C1` (контакт 15, SDA) и GND.
- Откройте `Apps → GPIO → I2C BMS Reader` для чтения метрик батареи SBS и выполнения сервисных операций.

## Заметки пака

Чтение и обслуживание SBS-аккумуляторов на контроллерах TI BQ30/BQ40 (через I2C).

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/gazirov/battery_reader)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Все приложения паков](/ru/apps/pack/)
