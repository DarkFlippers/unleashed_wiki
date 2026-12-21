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

![Скриншот Z5Flip на Flipper Zero](/pack/screens/z5flip.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Від'єднайте живлення 12V від Z-5R і підключіть його 2x4-піновий роз'єм перемичок: `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (живлення EEPROM)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`); контакт `1` залиште вільним.
- Відкрийте `Apps → GPIO → Programmers → Z5Flip` (`Info / connection` показує схему) і запустіть `Read: controller / file` (автозберігає `controller_last.bin` або завантажує 4/8 КБ `.bin` із `/ext/apps_data/z5flip/`).
- У `Base` використовуйте `Add key` (Normal/Master/Blocking/Inactive через DS1990 iButton, EM4100/H10301 RFID, `.ibtn`/`.rfid` або 12 hex-цифр) та `Set open time`.
- У `Edit keys list` фільтруйте, змінюйте типи, видаляйте або експортуйте ключі в `/ext/ibutton/` і `/ext/lfrfid/`, а потім виберіть `Save to: controller / file / both` (із перевіркою та пропозицією резервної копії) або `Erase controller`.

## Примітки пакету

Читання, редагування та запис баз ключів контролерів доступу IronLogic Z-5R напряму через I2C EEPROM (24C64/24C32), імпорт/експорт BaseZ5R `.bin` та експорт ключів у `.ibtn`/`.rfid`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Tobirg/z5flip)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Усі застосунки пакетів](/ua/apps/pack/)
