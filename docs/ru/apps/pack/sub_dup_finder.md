---
title: "Sub Duplicate Finder"
description: "Поиск и удаление дубликатов файлов .sub в хранилище."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Поиск и удаление дубликатов файлов .sub в хранилище.

![Скриншот Sub Duplicate Finder на Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Files` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Автор** | Endika |
| **Версия** | `1.3.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/sub_dup_finder) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Files → Sub Duplicate Finder`, выберите `Folder:` (`..` — на уровень выше) и нажмите `[Use this folder]` (сохраняется между запусками, по умолчанию `/ext/subghz`).
- Запустите `Find Duplicates` для сканирования файлов `*.sub` на один уровень вглубь выбранной папки (подпапки не сканируются; макс. 128 файлов за раз).
- Кандидаты сравниваются по CRC32 и размеру, затем проверяются побайтно перед тем, как `Delete` удалит выбранный файл `.sub` с SD-карты.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Endika/flipper-sub-dup)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/sub_dup_finder)
- [← Все приложения паков](/ru/apps/pack/)
