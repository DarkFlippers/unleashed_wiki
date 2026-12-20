---
title: "u-blox GPS"
description: "Застосунок для відображення та логування даних із GPS-модулів u-blox через I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Застосунок для відображення та логування даних із GPS-модулів u-blox через I2C.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `GPS` |
| **Шлях на SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Автор** | liamur |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/ublox) |

## Як користуватися

- Відкрийте `Apps → GPIO → GPS → u-blox GPS` і перегляньте `Wiring`, щоб підключити GPS-модуль u-blox через I2C (`C0` SCL / `C1` SDA).
- Виберіть `Data Display` для телеметрії наживо, `Sync Time to GPS` для синхронізації годинника Flipper або налаштуйте `Refresh Rate`, `Display Mode`, `Platform Model` і `Odo Mode`.
- Записані GPS-треки зберігаються у форматі `.kml`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/liamhays/ublox)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Усі застосунки пакетів](/ua/apps/pack/)
