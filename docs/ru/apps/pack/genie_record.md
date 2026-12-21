---
title: "Genie Door Recorder"
description: "Извлекает коды пульта гаражных ворот Genie в файл .GNE и воспроизводит файл .GNE для привода ворот Genie."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Извлекает коды пульта гаражных ворот Genie в файл .GNE и воспроизводит файл .GNE для привода ворот Genie.

![Скриншот Genie Door Recorder на Flipper Zero](/pack/screens/genie_record.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Автор** | jamisonderek |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/genie_record) |

## Как пользоваться

- Откройте `Apps → Sub-GHz → Genie Door Recorder` и настройте `Frequency` и `Genie File` в разделе `Config`.
- Выберите `Learn`, чтобы извлечь коды гаражного пульта Genie в файл `.GNE`, затем `Send` для воспроизведения сигнала на привод.
- Файлы сохраняются в `/ext/apps_data` (`.txt` / `.GNE`), поддерживается GPIO `A7 (pin 2)` для ввода-вывода сигнала.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/genie_record)
- [← Все приложения паков](/ru/apps/pack/)
