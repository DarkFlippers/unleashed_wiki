---
title: "Telink SWS"
description: "Мастер шины Telink SWire (SWS): определение чипа, чтение ОЗУ/регистров, снятие дампа SPI-флеш."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Мастер шины Telink SWire (SWS): определение чипа, чтение ОЗУ/регистров, снятие дампа SPI-флеш.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Автор** | ngxson |
| **Версия** | `0.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/telink_sws) |

## Как пользоваться

- Подключите линии SWS микроконтроллера Telink TLSR к GPIO Flipper `C0` (контакт 16), `C1` (контакт 15) и `C3` (контакт 7), а также GND.
- Откройте `Apps → GPIO → Programmers → Telink SWS` и используйте CLI-команду `sws` для опроса чипов, чтения ОЗУ/регистров и дампа SPI-флеша.

## Заметки пака

Мастер SWire (SWS) для чипов Telink TLSR — зондирование, чтение ОЗУ/регистров и дамп SPI-флеш методом bitbang с управлением через CLI-команду `sws`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/ngxson/flipper-telink)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Все приложения паков](/ru/apps/pack/)
