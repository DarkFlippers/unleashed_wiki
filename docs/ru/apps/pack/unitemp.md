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

![Скриншот Temp sensors reader на Flipper Zero](/pack/screens/unitemp.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите датчики к `3V3` (`pin 9`) и `GND` (`8`/`11`/`18`): Single/1-Wire `Data` к GPIO (предпочтительно `pin 17` `1W`); SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` GPIO; или I2C.
- Откройте `Apps → GPIO → Sensors → Temp sensors reader`, выберите `Add a new sensor`, задайте `Model`, `Name` и контакт или `I2C address`, затем `Save`.
- Считывайте температуру, влажность, давление, CO2, индекс жары, точку росы и индикаторы качества среды в реальном времени.
- Переключайте единицы (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) в `Settings`; конфигурации датчиков хранятся в `/ext/unitemp/sensors.cfg`.

## Заметки пака

DHT11/22, DS18B20, BMP280, HTU21x и другие.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/quen0n/unitemp-flipperzero)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Все приложения паков](/ru/apps/pack/)
