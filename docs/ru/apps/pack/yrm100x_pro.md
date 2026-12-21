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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите UHF-модуль YRM100/YRM100X по 5-проводному USART (перекрёстные `TX`/`RX` на `pin 13`/`14`, `VCC` на `pin 1` `5V`).
- Откройте `Apps → GPIO → UHF → YRM100X_PRO`, задайте параметры в `Configure` и запустите `Read (Single)`, `Read (Multi)`, `Read Full` или `Read Forever`.
- Используйте `Get Info Bank on Tag`, `Check TAG Rewritable` и `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`) для просмотра, правки, блокировки, уничтожения или выборочного клонирования банков EPC, TID, User и Reserved.
- Запустите `Test UMI Auto` для определения обратимых маркеров `PC3000`/`PC3400` у поддерживаемых моделей TID; Clone проверяет размеры целевых банков, верифицирует запись и откатывает при ошибке.

## Заметки пака

Инструмент чтения, записи, клонирования, блокировки (lock) и уничтожения (kill) меток UHF RFID для модуля YRM100X.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Все приложения паков](/ru/apps/pack/)
