---
title: "FN Tester"
description: "Тестер фискальных накопителей (ФН/ФН-М) российских онлайн-касс."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестер фискальных накопителей (ФН/ФН-М) российских онлайн-касс.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Автор** | Igor Danilov |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/fn_test) |

## Как пользоваться

- Откройте `Apps → GPIO → Testers → FN Tester` и подключите фискальный накопитель ФН/ФН-М по схеме на экране через UART (`TX` 13 / `RX` 14) или LPUART (`C0`/`C1`).
- Просматривайте идентификатор накопителя, фискальный статус и счётчики ресурса на экране; настройки сохраняются в `/ext/apps_data/fn_test/settings.txt`.

## Заметки пака

Стендовый тестер фискальных накопителей (ФН/ФН-М) российских касс по UART — идентификация, фискальный статус, счётчики ресурса и схема подключения на экране.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/polarikus/flipper-zero_fn_tester)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Все приложения паков](/ru/apps/pack/)
