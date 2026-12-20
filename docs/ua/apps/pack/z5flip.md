---
title: "Z5Flip"
description: "Z5Flip: редактор бази ключів контролера IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: редактор бази ключів контролера IronLogic Z-5R.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Автор** | Tobirg |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/z5flip) |

## Як користуватися

- Підключіть I2C EEPROM контролера IronLogic Z-5R (24C64/24C32) до пінів Flipper `C0` (пін 16, SCL) і `C1` (пін 15, SDA).
- Відкрийте `Apps → GPIO → Programmers → Z5Flip`, щоб зчитувати, редагувати, позначати, видаляти та записувати ключі бази.
- Імпортуйте/експортуйте `.bin`-файли BaseZ5R у `/ext/apps_data/z5flip` або експортуйте ключі як `.ibtn` (`/ext/ibutton`) і `.rfid` (`/ext/lfrfid`).

## Примітки пакету

Читання, редагування та запис баз ключів контролерів доступу IronLogic Z-5R напряму через I2C EEPROM (24C64/24C32), імпорт/експорт BaseZ5R `.bin` та експорт ключів у `.ibtn`/`.rfid`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/Tobirg/z5flip)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Усі застосунки пакетів](/ua/apps/pack/)
