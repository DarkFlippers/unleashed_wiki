---
title: "Text processor"
description: "Создание, просмотр и редактирование файлов до 2 ГБ прямо на Flipper Zero в виде текста UTF-8 (латиница и кириллица) или HEX со встроенной экранной клавиатурой."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Инструменты / Editors</span>
</div>

Создание, просмотр и редактирование файлов до 2 ГБ прямо на Flipper Zero в виде текста UTF-8 (латиница и кириллица) или HEX со встроенной экранной клавиатурой.

![Скриншот Text processor на Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Инструменты |
| **Подпапка** | `Editors` |
| **Путь на SD** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Автор** | @Fortunate |
| **Версия** | `2.5` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Editors → Text processor`: на стартовом экране `Left` открывает справку, `OK` — список файлов, `Right` — создание нового файла (последняя открытая папка запоминается между запусками).
- Новый файл: откройте папку (`Up`/`Down` — выбор, `Right` — войти, `Left` — на уровень выше), нажмите `OK`, введите имя (`.txt` уже стоит после курсора; сотрите его через `DEL` для другого расширения) и нажмите `OK` на клавиатуре.
- Просмотр и правка: `Up`/`Down` — по строкам, `Left`/`Right` — по страницам (удержание ускоряет прокрутку), `OK` — переход к правке/вводу, `Back` — шаг назад, удержание `OK` переключает режимы Текст/HEX, удержание `Back` выходит с запросом сохранения.
- Ввод: короткое `OK` — строчная буква, удержание `OK` — заглавная; `DEL` удаляет символ после курсора (удержание — перед курсором); верхняя правая клавиша переключает `ABC` (латиница), `123` (цифры/знаки) и `АБВ` (кириллица). В HEX `Up`/`Down` меняет цифру, `Left`/`Right` выбирает разряд, а `++` в конце файла добавляет байт.
- Ограничения: файлы до `2 ГБ` читаются частями; до `8 КБ` нового текста между сохранениями; кириллица поддерживается в тексте UTF-8 (не в именах новых файлов); при изменении размера файла требуется свободное место на SD не меньше его размера.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← Все приложения паков](/ru/apps/pack/)
