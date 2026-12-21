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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите 3.3V Philips I2S ЦАП: `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- Для встроенного тактирования `Internal` (без MCLK): подключите `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) или `MAX98357A` (`SD`→`VIN`); `TDA1541A` требует 16-битный режим и внешнее питание.
- Откройте `Apps → USB → USB I2S Audio`, настройте `Clock` (`Internal`, выход MCLK или внешний генератор) и `Settings`, затем подключите по USB (UAC1 без драйверов).
- Передаёт стерео 16 бит (`32–96 kHz`) или 24 бита (`32–48 kHz`); в `Status` отображаются частота дискретизации, заполнение буфера, пропуски, громкость/mute хоста и индикаторы L/R.

## Заметки пака

Звуковая карта USB Audio Class 1 для I2S-ЦАП на гребёнке GPIO — стерео 16 бит до 96 кГц / 24 бит до 48 кГц, асинхронное тактирование с громкостью и отключением звука с хоста, выбор MCLK и встроенная схема подключения.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xMasterX/flipper_i2s)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Все приложения паков](/ru/apps/pack/)
