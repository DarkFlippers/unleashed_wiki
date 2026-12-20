---
title: "Cross Remote"
description: "Надсилання кількох команд одним натисканням."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Надсилання кількох команд одним натисканням.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/xremote.fap` |
| **Автор** | Leedave |
| **Версія** | `3.5` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Відкрийте `Apps → Infrared → Cross Remote` і виберіть `New Command Chain`, щоб створити багатокроковий макрос.
- Додайте кроки `Infrared` (`.ir` із `/ext/infrared`), `SubGhz` (`.sub`) і `Pause`, налаштуйте `Set Timing` та натисніть `Save`.
- Використовуйте `Run Saved Command` або `Edit / Delete Command`, щоб запускати й редагувати макроси в `/ext/apps_data/xremote`.
- Підтримується живлення 5V GPIO (`pin 1`) під час передачі через зовнішні ІЧ- або Sub-GHz модулі.

## Примітки пакету

Макропульт в один клік: надсилає кілька команд IR/Sub-GHz.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/leedave/flipper-zero-cross-remote)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Усі застосунки пакетів](/ua/apps/pack/)
