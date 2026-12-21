---
title: "MQ-3 Alcometer"
description: "Алкотестер на основі датчика MQ-3 із динамічним калібруванням нуля та шкалою рівня сп’яніння."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Алкотестер на основі датчика MQ-3 із динамічним калібруванням нуля та шкалою рівня сп’яніння.

![Скриншот MQ-3 Alcometer на Flipper Zero](/pack/screens/alcohol_sensor.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Автор** | Serjantlk |
| **Версія** | `1.0.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть модуль MQ-3: `VCC` → пін 1 (`5V`), `GND` → пін 8 (`GND`), `HEATER` → `A7` (пін 2), `AOUT` → `C3` (пін 7, АЦП; використайте дільник напруги, щоб `AOUT` ніколи не перевищував `2.048V`).
- Відкрийте `Apps → GPIO → Sensors → MQ-3 Alcometer`, натисніть `OK` для 30-секундного прогріву з автокалібруванням нуля, а потім натисніть `OK` ще раз і дуйте протягом 10-секундного вимірювання.
- Результати показують пікову концентрацію, 5-рівневу шкалу сп'яніння (від `Sober` до `Critical`) та орієнтовний час протверезіння; нагрівач автоматично вимикається через 60 с простою.
- Керування: `OK` запускає новий тест, `Back` повертає/виходить, `Left` відкриває журнал вимірювань (`Up`/`Down` — прокрутка, `OK` — очищення з підтвердженням).
- Вимірювання дописуються до `/ext/apps_data/alcohol_sensor/measuring.log` у форматі `DD.MM.YY HH:MM - X.XXX mg/l`.

## Примітки пакету

Алкотестер, працює із зовнішнім модулем датчика алкоголю MQ-3.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/serjantlk/MQ-3-Alcometer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
