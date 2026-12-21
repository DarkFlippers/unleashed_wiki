---
title: "FlipNote"
description: "Повноцінний текстовий редактор для Flipper Zero. Відкривайте, редагуйте та зберігайте файли прямо на пристрої."
pack: base
category: "Tools"
appid: "flipnote"
lastUpdated: false
original: ["https://github.com/morty517/flipnote", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote"]
---
# FlipNote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipnote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Інструменти / Editors</span>
</div>

Повноцінний текстовий редактор для Flipper Zero. Відкривайте, редагуйте та зберігайте файли прямо на пристрої.

![Скриншот FlipNote на Flipper Zero](/pack/screens/flipnote.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Інструменти |
| **Підтека** | `Editors` |
| **Шлях на SD** | `/ext/apps/Tools/Editors/flipnote.fap` |
| **Автор** | morty517 |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipnote) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/morty517/flipnote" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Editors → FlipNote`; потоково читає великі файли з SD-карти через віртуальний буфер на ~80 рядків із перемиканням нумерації рядків і 8 рівнями масштабу (`0.25×`–`2.00×`).
- Редактор: `Up`/`Down` переходить по рядках, `Left`/`Right` прокручує горизонтально, коротке `OK` додає порожній рядок, довге `OK` редагує (символи `: " / \ | ? *`), коротке `Back` відкриває меню, довге `Back` виходить.
- Меню: `Left`/`Right` перемикає вкладки `F` (File), `E` (Edit) і `V` (View), `Up`/`Down` вибирає пункт, `OK` запускає, `Back` закриває.
- Використовуйте `Save As` із повним шляхом (наприклад, `/ext/notes/todo.txt`) чи іменем файлу, а у вкладці `E` — `Find` (`Up`/`Down` стрибає по збігах, `Back` виходить), `Find+Replace`, `Copy Line`, `Paste Line`, `Delete row` і `Goto Row`.

## Примітки пакету

+ додано кастомну клавіатуру з додатковими символами.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/morty517/flipnote)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipnote)
- [← Усі застосунки пакетів](/ua/apps/pack/)
