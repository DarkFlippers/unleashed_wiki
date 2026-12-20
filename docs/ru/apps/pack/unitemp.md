---
title: "Temp sensors reader"
description: "Универсальное приложение для чтения датчиков температуры."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Универсальное приложение для чтения датчиков температуры.

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Автор** | Quenon |
| **Версия** | `2.2` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/unitemp) |

## Как пользоваться

- Подключите поддерживаемый цифровой датчик (DHT11/22, DS18B20, BMP280, HTU21x и др.) по I2C, SPI, 1-Wire или к настраиваемому контакту GPIO.
- Откройте `Apps → GPIO → Sensors → Temp sensors reader`, выберите `Add a new sensor`, задайте `Model`, `Name` и контакт или `I2C address`, затем нажмите `Save`.
- Единицы измерения температуры и давления меняются в `Settings`; конфигурации датчиков сохраняются в `/ext/unitemp/sensors.cfg`.

## Заметки пака

DHT11/22, DS18B20, BMP280, HTU21x и другие.

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/quen0n/unitemp-flipperzero)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Все приложения паков](/ru/apps/pack/)
