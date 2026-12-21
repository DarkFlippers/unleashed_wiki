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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/DarkFlippers/flipper-dallas-tester" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → iButton → Dallas Tester`, виберіть `Test` (стендовий вимірювач лише для читання; ніколи не записує) і прикладіть ключ або заготовку DS1990A/RW1990/TM1990 до контактів iButton Flipper.
- Перевірте `FAM` (`01` для DS1990), `CRC ok`, медіанний `tPDL` (`~100–160 µs` — норма; клони з `80–90 µs` не проходять суворі домофони на кшталт Vizit), діапазон `lo`-`hi` та джитер `sdN` (`sd0`–`sd2` — стабільно).
- Також показує медіанну затримку `tPDH` і кількість валідних імпульсів `n=N` із 24 скидань у серії.
- Одне зелене миготіння світлодіода підтверджує виявлення ключа; `Bus low / Check contacts` свідчить про замикання або залипання шини 1-Wire.

## Примітки пакету

Стендовий вимірювач tPDL і коду сімейства лише для читання ключів та заготовок iButton / Dallas (DS1990A, RW1990, TM1990 …).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Усі застосунки пакетів](/ua/apps/pack/)
