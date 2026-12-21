---
title: "Sub-GHz Scheduler"
description: "Одиночная или циклическая отправка Sub-GHz-сигнала с заданным интервалом."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Одиночная или циклическая отправка Sub-GHz-сигнала с заданным интервалом.

![Скриншот Sub-GHz Scheduler на Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Автор** | Patrick Edwards |
| **Версия** | `3.5` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/subghz_scheduler) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/shalebridge/flipper-subghz-scheduler" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Sub-GHz Scheduler` и выберите `New Schedule` или `Load Schedule` (файлы `.sch` в `/ext/subghz_scheduler`).
- Выберите файл `.sub` или плейлист `.txt` и задайте `H:M:S` (`00:00:01`–`99:59:59`): `Left`/`Right` выбирают поле, `Up`/`Down` меняют значение, `OK` сохраняет, `Back` отменяет.
- Настройте интервал (`Relative` от конца до старта или `Precise` от старта до старта), режим (`Normal`/`Immediate`/`One-Shot`), число передач (`x1`–`x6`), задержку (`0–1000 ms`, шаг `50 ms`) и радиомодуль.
- Для плейлистов `.txt` задайте `Step` (`All` или `One`) и расписание `Uniform`, `Per Line` (`00:00:00` группирует строки) или ежедневное `Time` (`HH:MM:SS`).

## Заметки пака

Переработано @xMasterX для поддержки всех типов ключей.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Все приложения паков](/ru/apps/pack/)
