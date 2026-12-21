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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/frux-c/uhf_rfid" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите UHF-модуль YRM100 к UART Flipper (`TX` контакт 13 / `RX` контакт 14), `5V` (`pin 1`) и `A7` (`pin 2`).
- Откройте `Apps → GPIO → UHF → [YRM100] UHF RFID` и запускайте одиночное или групповое чтение меток (списком) для просмотра банков EPC, TID, USER и разблокированного RFU (банк 00).
- Просматривайте дампы `Saved`, записывайте банки EPC, USER или RFU (TID нельзя перезаписать при блокировке) и настраивайте `Baudrate`, `Power(DBM)`, `Region` и перестройку частоты.

## Заметки пака

В разработке (WIP) -> (+ добавлена иконка от @xMasterX).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/frux-c/uhf_rfid)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Все приложения паков](/ru/apps/pack/)
