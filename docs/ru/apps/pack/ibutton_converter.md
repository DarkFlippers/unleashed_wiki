---
title: "iButton Converter"
description: "Конвертер ключей Cyfral и Metakom в формат Dallas."
pack: base
category: "iButton"
appid: "ibutton_converter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/ibutton_converter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/ibutton_converter"]
---
# iButton Converter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ibutton_converter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Конвертер ключей Cyfral и Metakom в формат Dallas.

![Скриншот iButton Converter на Flipper Zero](/pack/screens/ibutton_converter.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | iButton |
| **Путь на SD** | `/ext/apps/iButton/ibutton_converter.fap` |
| **Автор** | @leptopt1los |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/ibutton_converter) |

## Как пользоваться

- Откройте `Apps → iButton → iButton Converter` и выберите сохранённый файл `.ibtn` формата Metakom или Cyfral из `/ext/ibutton`.
- Выберите режим преобразования: `Direct` или `Reversed` для Metakom, либо `C1`–`C7` (включая `C2 (Alt)`) для Cyfral.
- При необходимости проверьте `Info`, затем выберите `Save` и введите имя файла для экспорта ключа Dallas `.ibtn`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Leptopt1los/ibutton_converter)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/ibutton_converter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ibutton_converter)
- [← Все приложения паков](/ru/apps/pack/)
