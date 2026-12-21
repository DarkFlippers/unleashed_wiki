---
title: "DCF77 Clock Spoof"
description: "Имитация сигнала точного времени DCF77 с задаваемым временем через RFID-антенну и пин GPIO A4."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты / Clocks</span>
</div>

Имитация сигнала точного времени DCF77 с задаваемым временем через RFID-антенну и пин GPIO A4.

![Скриншот DCF77 Clock Spoof на Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Подпапка** | `Clocks` |
| **Путь на SD** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Автор** | mdaskalov & Molodos |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Clocks → DCF77 Clock Spoof`; расположите часы с DCF77 в пределах `50 cm` от RFID-антенны (синхронизация занимает 2–5 мин) или используйте ШИМ `77.5 kHz` на GPIO `A4` (контакт 4).
- Базовое управление: `OK` переключает мигание светодиода, `Up`/`Down` меняет `CEST` (летнее время) и `CET`, `Left`/`Right` открывает режим редактирования.
- В режиме редактирования: `Left`/`Right` выбирает часы/минуты/секунды, `Up`/`Down` изменяет значение (при переполнении меняется дата), `OK` сохраняет, `Back` отменяет.
- Для выхода GPIO `A4` подключите ферритовую антенну через резистор `330 Ω` и конденсатор к `GND` (или маленький наушник/пищалку); держите малую дальность для локальных тестов.

## Заметки пака

Форк dcf77-clock-sync.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/molodos/dcf77-clock-spoof)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← Все приложения паков](/ru/apps/pack/)
