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

- Відкрийте `Apps → USB → USB I2S Audio` і перегляньте `Wiring`, щоб підключити зовнішній I2S ЦАП (і за потреби MCLK) до роз'єму GPIO.
- Налаштуйте `Clock` і `Settings`, а потім підключіть Flipper до хоста через USB для потокової передачі аудіо 16-біт/96 kHz або 24-біт/48 kHz.
- Відстежуйте активну частоту потоку, гучність хоста та стан вимкнення звуку на екрані `Status`.

## Примітки пакету

Звукова карта USB Audio Class 1 для зовнішнього I2S ЦАП на GPIO — стерео 16-біт до 96 кГц / 24-біт до 48 кГц, асинхронне тактування з керуванням гучністю та mute від хоста, вибір MCLK і вбудована схема підключення.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/xMasterX/flipper_i2s)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Усі застосунки пакетів](/ua/apps/pack/)
