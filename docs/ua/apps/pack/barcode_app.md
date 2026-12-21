---
title: "Barcode App"
description: "Застосунок для відображення різних штрихкодів на екрані Flipper."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Застосунок для відображення різних штрихкодів на екрані Flipper.

![Скриншот Barcode App на Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/barcode_app.fap` |
| **Автор** | @Kingal1337, AzureSky |
| **Версія** | `2.1` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/barcode_app) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Barcode App` і виберіть `Create Barcode` (`Left`/`Right` перемикає формат), `Load Barcode` або `Edit Barcode` (прокрутіть форму редагування донизу, щоб видалити).
- Підтримуються `UPC-A` (11/12 цифр), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C` та `QR Code` версії 1 (до 41 цифри, 25 алфавітно-цифрових або 17 ASCII-символів).
- Клавіатури введення обмежують символи допустимими для формату; UPC/EAN автоматично обчислюють контрольну цифру для короткої довжини, Code 128C доповнює непарну кількість цифр, а пробіли й дефіси ігноруються.
- Збережені записи `.txt` містяться в `/ext/apps_data/barcodes`; у разі помилки валідації перегляньте `Error Codes Info`.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/apps/barcode)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Kingal1337/flipper-barcode-generator)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/barcode_app)
- [← Усі застосунки пакетів](/ua/apps/pack/)
