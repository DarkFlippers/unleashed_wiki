---
title: "Sub-GHz Editor"
description: "Редактор Sub-GHz: изменение частотных пресетов, пользовательских частот и кодов ключей в сохранённых Sub-GHz-файлах."
pack: extra
category: "Sub-GHz"
appid: "subghz_editor"
lastUpdated: false
original: ["https://github.com/vazgen3201/flipper-subghz-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor"]
---
# Sub-GHz Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Редактор Sub-GHz: изменение частотных пресетов, пользовательских частот и кодов ключей в сохранённых Sub-GHz-файлах.

![Скриншот Sub-GHz Editor на Flipper Zero](/pack/screens/subghz_editor.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Files` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Files/subghz_editor.fap` |
| **Автор** | Vazgen Grigoryan |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/subghz_editor) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/vazgen3201/flipper-subghz-editor" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Files → Sub-GHz Editor` и выберите `Open .sub File` из `/ext/subghz` (или откройте `.sub` напрямую из File Manager).
- Просмотрите `Proto:`, переключите стандартные пресеты частот (`315`–`915 MHz`) или введите произвольное значение в Гц/МГц с проверкой диапазонов CC1101 (`300–348`, `387–464`, `779–928 MHz`).
- Редактируйте шестнадцатеричный ключ `Key:` прямо на устройстве с проверкой hex на лету.
- Выберите `Save (Overwrite)` для перезаписи файла на месте или `Save As Copy` для создания отдельной копии `_edit.sub`.

## Заметки пака

Редактирование частотного пресета, пользовательской частоты и HEX-кода ключа в сохранённых файлах .sub с перезаписью или сохранением копии.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/vazgen3201/flipper-subghz-editor)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/subghz_editor)
- [← Все приложения паков](/ru/apps/pack/)
