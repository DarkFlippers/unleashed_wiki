---
title: "EM4100 Key generator"
description: "Генерує списки ключів EM4100 із вибраного RFID-файлу для застосунку RFID Fuzzer."
pack: extra
category: "RFID"
appid: "key_generator"
lastUpdated: false
original: ["https://github.com/Milk-Cool/fz-em4100-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator"]
---
# EM4100 Key generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/key_generator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Генерує списки ключів EM4100 із вибраного RFID-файлу для застосунку RFID Fuzzer.

![Скриншот EM4100 Key generator на Flipper Zero](/pack/screens/key_generator.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | RFID |
| **Шлях на SD** | `/ext/apps/RFID/key_generator.fap` |
| **Автор** | @Milk-Cool |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/key_generator) |

## Як користуватися

- Відкрийте `Apps → RFID → EM4100 Key generator` і виберіть наявний `.rfid`-файл ключа EM4100 із `/ext/lfrfid`.
- Згенеруйте список похідних ключів, який зберігається у `/ext/rfidfuzzer/generated.txt` для використання з застосунком RFID Fuzzer.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/Milk-Cool/fz-em4100-generator)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/key_generator)
- [← Усі застосунки пакетів](/ua/apps/pack/)
