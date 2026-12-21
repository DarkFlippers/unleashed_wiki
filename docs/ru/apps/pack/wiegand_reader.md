---
title: "Wiegand Reader"
description: "Приложение для тестирования считывателей и клавиатур с интерфейсом Wiegand."
pack: extra
category: "GPIO"
appid: "wiegand_reader"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wiegand"]
---
# Wiegand Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wiegand_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Приложение для тестирования считывателей и клавиатур с интерфейсом Wiegand.

![Скриншот Wiegand Reader на Flipper Zero](/pack/screens/wiegand_reader.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/wiegand_reader.fap` |
| **Автор** | @jamisonderek |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/wiegand_reader) |

## Как пользоваться

- Откройте `Apps → GPIO → Wiegand Reader` и изучите `Instructions` перед подключением считывателя/клавиатуры Wiegand к GPIO (`A4`, `A6`, `A7`, `B3`) и 5V (контакт 1).
- Выберите `Read` или `Scan w/AutoSave` для перехвата сигналов и `Load` для просмотра сохранённых захватов из `/ext/apps_data` (используйте только на собственных устройствах).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wiegand)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/wiegand_reader)
- [← Все приложения паков](/ru/apps/pack/)
