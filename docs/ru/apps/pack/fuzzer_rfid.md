---
title: "RFID Fuzzer"
description: "Фаззер для считывателей LF RFID."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Фаззер для считывателей LF RFID.

![Скриншот RFID Fuzzer на Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Автор** | gid9798 xMasterX |
| **Версия** | `1.8` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Как пользоваться

- Откройте `Apps → RFID → RFID Fuzzer` и выберите протокол 125 кГц вместе со встроенным списком UID или пользовательским словарём `.txt` из `/ext/rfidfuzzer`.
- Поднесите Flipper к RFID-считывателю, чтобы проверить стандартные/частые UID и оценить реакцию считывателя.

## Заметки пака

Оригинал: Ganapati & xMasterX.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/rfid/fuzzer)

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Все приложения паков](/ru/apps/pack/)
