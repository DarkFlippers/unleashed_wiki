---
title: "FZReader"
description: "Читалка електронних книг у форматі EPUB."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Читалка електронних книг у форматі EPUB.

![Скриншот FZReader на Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/fzreader.fap` |
| **Автор** | @leptopt1los |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/fzreader) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Розмістіть незашифровані книги `.epub` на SD-карті, відкрийте `Apps → Tools → FZReader` і виберіть книгу (підтримує латиницю та кирилицю; без ZIP64, зображень і табличної верстки).
- Керування читанням: `Left`/`Right` перегортає сторінки, утримання `Up`/`Down` змінює розмір шрифту, `OK` відкриває інформацію про книгу й перехід на сторінку, `Back` вибирає іншу книгу, а утримання `Back` зберігає позицію і виходить.
- На екрані інформації/переходу натискайте `Left`/`Right` для кроку в 1 сторінку або утримуйте для прискорення (`1`→`2`→`4`→...→`64` сторінок), `OK` для переходу, `Back` для скасування або утримання `Back` для збереження і виходу.
- Позиція читання та розмір шрифту зберігаються у `/ext/apps_data/fzreader/state.txt`, автоматично відкриваючи останню книгу, якщо шлях і розмір файлу збігаються.

## Примітки пакету

Читалка EPUB — підтримка кирилиці та латиниці, налаштування розміру шрифту, перехід за розділами/сторінками, збереження та відновлення позиції читання.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Leptopt1los/fzreader)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fzreader)
- [← Усі застосунки пакетів](/ua/apps/pack/)
