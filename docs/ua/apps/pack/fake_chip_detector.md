---
title: "Fake Chip Detector"
description: "Перевіряє, чи справді I2C-датчик є тією мікросхемою, під виглядом якої його продали, ще до впаювання."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Перевіряє, чи справді I2C-датчик є тією мікросхемою, під виглядом якої його продали, ще до впаювання.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Автор** | hleserg |
| **Версія** | `0.13` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть I2C-датчик (спочатку землю, лише 3.3V): пін 8 → GND, пін 9 → 3V3, пін 15 → SDA, пін 16 → SCL.
- Відкрийте `Apps → GPIO → Programmers → Fake Chip Detector` і виберіть `Scan I2C bus` або `Scan 1-Wire` (підказки див. у `How to wire`).
- Використовуйте `Live tests`, `UART self-test` і `Settings`, щоб налаштувати швидкість опитування, сповіщення й автозбереження логів.

## Примітки пакету

Зчитує заводський регістр ID I2C-датчика, щоб визначити його справжність.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/hleserg/flipper-fake-chip-detector)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Усі застосунки пакетів](/ua/apps/pack/)
