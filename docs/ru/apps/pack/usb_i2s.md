---
title: "USB I2S Audio"
description: "Звуковая карта USB Audio Class 1: стерео 16 бит до 96 кГц / 24 бит до 48 кГц, I2S (SAI1) на гребёнке GPIO, опциональный MCLK."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Звуковая карта USB Audio Class 1: стерео 16 бит до 96 кГц / 24 бит до 48 кГц, I2S (SAI1) на гребёнке GPIO, опциональный MCLK.

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/usb_i2s.fap` |
| **Автор** | xMasterX(MMX) |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → USB → USB I2S Audio` и проверьте `Wiring` для подключения внешнего I2S ЦАП (и опционально MCLK) к разъёму GPIO.
- Настройте `Clock` и `Settings`, затем подключите Flipper к хосту по USB для передачи звука 16-бит/96 кГц или 24-бит/48 кГц.
- Отслеживайте активную частоту дискретизации, громкость хоста и состояние отключения звука на экране `Status`.

## Заметки пака

Звуковая карта USB Audio Class 1 для I2S-ЦАП на гребёнке GPIO — стерео 16 бит до 96 кГц / 24 бит до 48 кГц, асинхронное тактирование с громкостью и отключением звука с хоста, выбор MCLK и встроенная схема подключения.

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/xMasterX/flipper_i2s)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Все приложения паков](/ru/apps/pack/)
