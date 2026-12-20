---
title: "Genie Door Recorder"
description: "Витягує коди з пульта гаражних воріт Genie у файл .GNE, а також відтворює .GNE-файл для відкривання воріт Genie."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Витягує коди з пульта гаражних воріт Genie у файл .GNE, а також відтворює .GNE-файл для відкривання воріт Genie.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Автор** | jamisonderek |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/genie_record) |

## Як користуватися

- Відкрийте `Apps → Sub-GHz → Genie Door Recorder` і налаштуйте `Frequency` та `Genie File` у `Config`.
- Виберіть `Learn`, щоб витягти коди гаражного пульта Genie у `.GNE`-файл, а потім натисніть `Send` для відтворення сигналу на привід.
- Файли зберігаються в `/ext/apps_data` (`.txt` / `.GNE`), а для вводу/виводу сигналу підтримується GPIO `A7 (pin 2)`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/genie_record)
- [← Усі застосунки пакетів](/ua/apps/pack/)
