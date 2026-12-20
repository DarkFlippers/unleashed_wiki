---
title: "YRM100X_PRO"
description: "Набор инструментов UHF RFID для чтения, записи, клонирования и работы с метками."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Набор инструментов UHF RFID для чтения, записи, клонирования и работы с метками.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `UHF` |
| **Путь на SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Автор** | @AlexeySmirnov74 |
| **Версия** | `1.7` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/yrm100x_pro) |

## Как пользоваться

- Подключите UHF RFID-модуль YRM100X к UART Flipper (`TX` 13 / `RX` 14) и 5V (контакт 1).
- Откройте `Apps → GPIO → UHF → YRM100X_PRO`, настройте `Configure`, затем запустите `Read (Single)`, `Read (Multi)`, `Read Full` или `Read Forever`.
- Используйте `Get Info Bank on Tag`, `Check TAG Rewritable` и `Saved Dumps` для записи, клонирования, блокировки или уничтожения меток; данные сохраняются в `/ext/apps_data/yrm100x_pro/`.

## Заметки пака

Инструмент чтения, записи, клонирования, блокировки (lock) и уничтожения (kill) меток UHF RFID для модуля YRM100X.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Все приложения паков](/ru/apps/pack/)
