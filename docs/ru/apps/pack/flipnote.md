---
title: "FlipNote"
description: "Полноценный текстовый редактор для Flipper Zero: открывайте, редактируйте и сохраняйте файлы прямо на устройстве."
pack: base
category: "Tools"
appid: "flipnote"
lastUpdated: false
original: ["https://github.com/morty517/flipnote", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote"]
---
# FlipNote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipnote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Инструменты / Editors</span>
</div>

Полноценный текстовый редактор для Flipper Zero: открывайте, редактируйте и сохраняйте файлы прямо на устройстве.

![Скриншот FlipNote на Flipper Zero](/pack/screens/flipnote.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Инструменты |
| **Подпапка** | `Editors` |
| **Путь на SD** | `/ext/apps/Tools/Editors/flipnote.fap` |
| **Автор** | morty517 |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipnote) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/morty517/flipnote" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Editors → FlipNote`; редактор читает большие файлы с SD-карты через виртуальный буфер (~80 строк) с опциональной нумерацией строк и 8 уровнями масштаба (`0.25×`–`2.00×`).
- Редактор: `Up`/`Down` — перемещение по строкам, `Left`/`Right` — горизонтальная прокрутка, короткое `OK` добавляет пустую строку, длинное `OK` редактирует (символы `: " / \ | ? *`), короткое `Back` открывает меню, длинное `Back` выходит.
- Меню: `Left`/`Right` переключает вкладки `F` (Файл), `E` (Правка) и `V` (Вид), `Up`/`Down` выбирает пункт, `OK` запускает, `Back` закрывает.
- Используйте `Save As` с полным путём (например, `/ext/notes/todo.txt`) или именем файла, а вкладку `E` — для `Find` (`Up`/`Down` переходит по совпадениям, `Back` выходит), `Find+Replace`, `Copy Line`, `Paste Line`, `Delete row` и `Goto Row`.

## Заметки пака

+ добавлена пользовательская клавиатура с дополнительными символами.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/morty517/flipnote)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipnote)
- [← Все приложения паков](/ru/apps/pack/)
