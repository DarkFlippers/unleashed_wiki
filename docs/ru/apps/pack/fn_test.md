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

![Скриншот FN Tester на Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Автор** | Igor Danilov |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/fn_test) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите фискальный накопитель ФН/ФН-М к UART Flipper: `TX` (контакт 13), `RX` (контакт 14), `GND` и `+3.3V` (или LPUART `C0`/`C1`); автоопределение модулей расширения отключено во время работы, а логирование по USB остаётся активным.
- Откройте `Apps → GPIO → Testers → FN Tester` (выберите EN/RU при первом запуске или через `Language / Язык`; сохраняется в `/ext/apps_data/fn_test/settings.txt`) и при необходимости откройте встроенную распиновку.
- Считывает серийный номер ФН, фазу жизни, номера смены и чека, статус ОФД, версии ФФД, тип (МГМ или боевой), остаток памяти на 5 лет/30 дней и флаги предупреждений.
- Навигация: `Up`/`Down` (строки), `Left`/`Right` (страницы или кнопки подтверждения), `OK` (открыть/подтвердить), `Back` (назад); очистка тестового МГМ (`60 16`) требует подтверждения и не прерывается (~30 с).

## Заметки пака

Стендовый тестер фискальных накопителей (ФН/ФН-М) российских касс по UART — идентификация, фискальный статус, счётчики ресурса и схема подключения на экране.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/polarikus/flipper-zero_fn_tester)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Все приложения паков](/ru/apps/pack/)
