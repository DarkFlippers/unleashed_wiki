---
title: "IR RAW Edit"
description: "Відкрийте інфрачервоний файл .ir, перегляньте форму сигналу, виберіть початок і кінець стрілками та збережіть обрізану частину як RAW-сигнал."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Відкрийте інфрачервоний файл .ir, перегляньте форму сигналу, виберіть початок і кінець стрілками та збережіть обрізану частину як RAW-сигнал.

![Скриншот IR RAW Edit на Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Автор** | Lechnio |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/ir_raw_edit) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → IR RAW Edit` і виберіть `Select .ir file` із `/ext/infrared` або `Merge .ir signals` (лише аналіз і редагування — ніколи не передає ІЧ).
- Автоматично знаходить найдовший чистий кадр маркерами `A`/`B`, перемикаючись із режиму огинаючої (щільності фронтів) на реальний прямокутний сигнал при збільшенні понад ~`40 ms`, із верхньою оглядовою смужкою.
- Утримуйте `OK` для меню дій: `Save` фрагмент A..B як новий `.ir`, `Decode` кадри декодерами прошивки, вирізати середні сегменти або скасувати дію.
- Налаштуйте `Normalize jitter`, `Merge gap` і `Repeat` у `Config` або об'єднайте кнопки з кількох `.ir`-файлів в один відтворюваний RAW-сигнал.

## Примітки пакету

Обрізання, вирізання, скасування дій та об’єднання збережених .ir-сигналів, нормалізація джитеру, декодування виділеної ділянки та збереження у RAW або розпізнаному форматі.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Lechnio/IR-RAW-Edit)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ir_raw_edit)
- [← Усі застосунки пакетів](/ua/apps/pack/)
