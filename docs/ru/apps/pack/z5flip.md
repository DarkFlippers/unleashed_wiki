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

![Скриншот Z5Flip на Flipper Zero](/pack/screens/z5flip.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Отключите питание 12V от контроллера Z-5R и подключите его 2x4 перемычку: `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (питание EEPROM)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`); контакт `1` оставьте неподключённым.
- Откройте `Apps → GPIO → Programmers → Z5Flip` (распиновка в `Info / connection`) и выберите `Read: controller / file` (автосохраняет `controller_last.bin` или загружает 4/8 КБ `.bin` из `/ext/apps_data/z5flip/`).
- В `Base` используйте `Add key` (обычный/мастер/блокирующий/неактивный через DS1990 iButton, EM4100/H10301 RFID, `.ibtn`/`.rfid` или 12 hex-цифр) и `Set open time`.
- Используйте `Edit keys list` для фильтрации, смены типов, удаления или экспорта в `/ext/ibutton/` и `/ext/lfrfid/`, затем `Save to: controller / file / both` (с проверкой и запросом бэкапа) или `Erase controller`.

## Заметки пака

Чтение, редактирование и запись баз ключей контроллера СКУД IronLogic Z-5R напрямую через I2C EEPROM (24C64/24C32), импорт/экспорт `.bin` BaseZ5R и экспорт ключей в `.ibtn`/`.rfid`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Tobirg/z5flip)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Все приложения паков](/ru/apps/pack/)
