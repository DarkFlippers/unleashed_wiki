---
title: "USB I2S Audio"
description: "Звукова карта USB Audio Class 1: стерео 16-біт до 96 кГц / 24-біт до 48 кГц, I2S (SAI1) на роз’ємі GPIO, опціональний MCLK."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Звукова карта USB Audio Class 1: стерео 16-біт до 96 кГц / 24-біт до 48 кГц, I2S (SAI1) на роз’ємі GPIO, опціональний MCLK.

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/usb_i2s.fap` |
| **Автор** | xMasterX(MMX) |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть 3.3V ЦАП Philips I2S: `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- Для типового тактування `Internal` (без MCLK): підключіть `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) або `MAX98357A` (`SD`→`VIN`); `TDA1541A` потребує 16-бітного режиму й зовнішнього живлення.
- Відкрийте `Apps → USB → USB I2S Audio`, налаштуйте `Clock` (`Internal`, вихід MCLK або зовнішній генератор) і `Settings`, а потім підключіться через USB (UAC1 без драйверів).
- Передає стерео 16-біт (`32–96 kHz`) або 24-біт (`32–48 kHz`); у `Status` перевіряйте частоту дискретизації, заповнення буфера, випадіння, гучність/mute хоста та індикатори L/R.

## Примітки пакету

Звукова карта USB Audio Class 1 для зовнішнього I2S ЦАП на GPIO — стерео 16-біт до 96 кГц / 24-біт до 48 кГц, асинхронне тактування з керуванням гучністю та mute від хоста, вибір MCLK і вбудована схема підключення.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xMasterX/flipper_i2s)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Усі застосунки пакетів](/ua/apps/pack/)
