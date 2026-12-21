---
title: "FZReader"
description: "Читалка электронных книг в формате EPUB."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Читалка электронных книг в формате EPUB.

![Скриншот FZReader на Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/fzreader.fap` |
| **Автор** | @leptopt1los |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/fzreader) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Поместите незашифрованные книги `.epub` на SD-карту, затем откройте `Apps → Tools → FZReader` и выберите книгу (поддерживаются латиница и кириллица; без ZIP64, изображений и таблиц).
- Управление чтением: `Left`/`Right` листает страницы, удержание `Up`/`Down` меняет размер шрифта, `OK` открывает инфо о книге и переход к странице, `Back` выбирает другую книгу, удержание `Back` сохраняет позицию и выходит.
- На экране перехода нажимайте `Left`/`Right` для шага на 1 страницу или удерживайте для ускорения (`1`→`2`→`4`→...→`64` стр.), `OK` — перейти, `Back` — отмена, удержание `Back` — сохранить и выйти.
- Позиция чтения и размер шрифта сохраняются в `/ext/apps_data/fzreader/state.txt`; последняя книга открывается автоматически, если путь и размер файла не изменились.

## Заметки пака

Читалка книг EPUB — кириллица и латиница, настройка размера шрифта, переход по главам и страницам, сохранение и восстановление позиции чтения.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Leptopt1los/fzreader)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fzreader)
- [← Все приложения паков](/ru/apps/pack/)
