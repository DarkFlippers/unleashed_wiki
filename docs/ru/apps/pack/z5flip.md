---
title: "Z5Flip"
description: "Z5Flip: редактор базы ключей контроллеров IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: редактор базы ключей контроллеров IronLogic Z-5R.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Автор** | Tobirg |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/z5flip) |

## Как пользоваться

- Подключите I2C EEPROM контроллера IronLogic Z-5R (24C64/24C32) к Flipper: `C0` (контакт 16, SCL) и `C1` (контакт 15, SDA).
- Откройте `Apps → GPIO → Programmers → Z5Flip` для чтения, редактирования, пометки, удаления и записи записей базы ключей.
- Импортируйте/экспортируйте `.bin`-файлы BaseZ5R в `/ext/apps_data/z5flip` либо экспортируйте ключи в форматы `.ibtn` (`/ext/ibutton`) и `.rfid` (`/ext/lfrfid`).

## Заметки пака

Чтение, редактирование и запись баз ключей контроллера СКУД IronLogic Z-5R напрямую через I2C EEPROM (24C64/24C32), импорт/экспорт `.bin` BaseZ5R и экспорт ключей в `.ibtn`/`.rfid`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/Tobirg/z5flip)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Все приложения паков](/ru/apps/pack/)
