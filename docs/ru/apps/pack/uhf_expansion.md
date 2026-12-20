---
title: "UHF Expansion"
description: "Считыватель инвентаризации UHF RFID через GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Считыватель инвентаризации UHF RFID через GPIO UART.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `UHF` |
| **Путь на SD** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Автор** | MTools Tec |
| **Версия** | `1.9` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/uhf_expansion) |

## Как пользоваться

- Подключите плату расширения MTools UHF к UART Flipper (`TX` 13 / `RX` 14) и управляющим контактам `A7` (контакт 2) и `C0` (контакт 16).
- Откройте `Apps → GPIO → UHF → UHF Expansion` для инвентарного сканирования, фильтрации EPC, чтения/записи памяти меток и выбора региональных пресетов (FCC, ETSI, CHN, пользовательский).
- Сохранённые библиотеки меток хранятся в `/ext/apps_data/uhf_expansion/`.

## Заметки пака

Инвентаризация UHF RFID, чтение/запись памяти меток, фильтрация по EPC, региональные и частотные пресеты (FCC, ETSI, CHN, пользовательские) и библиотека сохранённых меток для платы расширения MTools UHF.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/mtoolstec/fz-uhf-expansion)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Все приложения паков](/ru/apps/pack/)
