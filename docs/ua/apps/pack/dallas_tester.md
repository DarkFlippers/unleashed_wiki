---
title: "Dallas Tester"
description: "Тестер лише для читання ключів і заготовок Dallas iButton: вимірює тривалість імпульсу присутності 1-Wire (tPDL) лічильником тактів DWT із діапазоном/джитером, tPDH і кодом сімейства. Ніколи не записує на ключ."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Тестер лише для читання ключів і заготовок Dallas iButton: вимірює тривалість імпульсу присутності 1-Wire (tPDL) лічильником тактів DWT із діапазоном/джитером, tPDH і кодом сімейства. Ніколи не записує на ключ.

![Скриншот Dallas Tester на Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | iButton |
| **Шлях на SD** | `/ext/apps/iButton/dallas_tester.fap` |
| **Автор** | mishamyte |
| **Версія** | `0.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Відкрийте `Apps → iButton → Dallas Tester` і виберіть `Test` (прилад лише для читання; ніколи не записує на ключі).
- Прикладіть ключ або заготовку Dallas iButton (DS1990A, RW1990, TM1990) до контактів iButton на Flipper.
- Перевірте `FAM` (`01` для DS1990), `CRC ok` і медіанне значення `tPDL` (~100–160 мкс свідчить про надійну заготовку для вибагливих домофонів).

## Примітки пакету

Стендовий вимірювач tPDL і коду сімейства лише для читання ключів та заготовок iButton / Dallas (DS1990A, RW1990, TM1990 …).

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Усі застосунки пакетів](/ua/apps/pack/)
