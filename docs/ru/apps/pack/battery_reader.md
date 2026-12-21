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

![Скриншот I2C BMS Reader на Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Автор** | gazirov |
| **Версия** | `0.4.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите шину SMBus/I2C умного аккумулятора (только логика 3.3V) к контактам Flipper `C0` (контакт 16, `SCL`), `C1` (контакт 15, `SDA`) и `GND`; питайте батарею от собственной сборки, но никогда от GPIO Flipper.
- Откройте `Apps → GPIO → I2C BMS Reader`, чтобы просканировать шину, считать метрики SBS (напряжение, ток, заряд, ёмкость, циклы, напряжение по ячейкам) и экспортировать отчёты с датой на SD-карту.
- Автоматически определяет профили DJI `BQ40z307`/`BQ9003` и `BQ30z55`/`BQ30z554` с пресетами DJI/TI `Unseal` и `Full Access`, сбросом `Clear PF` с подтверждением удержанием и `Seal / Reset Access`.
- Безопасность: устраните физические неисправности перед сбросом PF, всегда запечатывайте контроллер обратно после обслуживания и не работайте с повреждёнными батареями; запись в BQ30 блокируется, если любая ячейка `< 3600 mV`, `> 4400 mV` или разброс `> 200 mV`.

## Заметки пака

Чтение и обслуживание SBS-аккумуляторов на контроллерах TI BQ30/BQ40 (через I2C).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/gazirov/battery_reader)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Все приложения паков](/ru/apps/pack/)
