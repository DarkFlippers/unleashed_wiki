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

![Скриншот Fake Chip Detector на Flipper Zero](/pack/screens/fake_chip_detector.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть I2C-датчик (лише `3.3V`, спочатку земля): пін 8 → `GND`, пін 9 → `3V3`, пін 15 → `SDA`, пін 16 → `SCL`; пункт `How to wire` показує живий стан ліній і виявляє помилкові підтяжки `SDA` на інших пінах.
- Відкрийте `Apps → GPIO → Programmers → Fake Chip Detector` і запустіть `Scan I2C bus` або `Scan 1-Wire`, щоб ідентифікувати 82 підтримувані мікросхеми за ID регістра та зрозумілим описом ролі (наприклад, BMP280 проти BME280, MPU6500 проти MPU9250).
- Запустіть `Live tests` (включно з власними тестами з SD-карти), щоб перевірити фактичну роботу датчика й сформувати звіт на екрані.
- Використовуйте `UART self-test` і `Settings` для налаштування швидкості опитування, сповіщень та автозбереження логів.

## Примітки пакету

Зчитує заводський регістр ID I2C-датчика, щоб визначити його справжність.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/hleserg/flipper-fake-chip-detector)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Усі застосунки пакетів](/ua/apps/pack/)
