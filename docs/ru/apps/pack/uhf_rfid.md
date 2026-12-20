---
title: "[YRM100] UHF RFID"
description: "Использует модуль YRM100 для работы с UHF RFID."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Использует модуль YRM100 для работы с UHF RFID.

![Скриншот [YRM100] UHF RFID на Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `UHF` |
| **Путь на SD** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Автор** | @frux-c |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Как пользоваться

- Подключите UHF RFID-модуль YRM100 к UART Flipper (`TX` 13 / `RX` 14), 5V (контакт 1) и `A7` (контакт 2).
- Откройте `Apps → GPIO → UHF → [YRM100] UHF RFID` и выберите `Read Tag` или `Saved`, чтобы просмотреть банки EPC, TID и USER.
- Используйте `Write` (`Write EPC`, `Write User` и др.) и настройте `Baudrate`, `Power(DBM)` и `Region` в параметрах модуля.

## Заметки пака

В разработке (WIP) -> (+ добавлена иконка от @xMasterX).

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/frux-c/uhf_rfid)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Все приложения паков](/ru/apps/pack/)
