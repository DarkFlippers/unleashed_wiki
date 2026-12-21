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

![Скриншот Telink SWS на Flipper Zero](/pack/screens/telink_sws.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите линию `SWS` целевого чипа к Flipper `C0` (`pin 16`), `C1` (`pin 15`) или `C3` (`pin 7`), `VCC` к `3V3` (`pin 9`) и `GND` к `GND`.
- Откройте `Apps → GPIO → Programmers → Telink SWS` и выполните `sws help` через CLI Flipper, чтобы посмотреть команды и состояние пинов/таймингов.
- Инициализируйте чип TLSR командами `sws power on`, `sws pin c0` и `sws act`, затем определите его через `sws id` и `sws jedec`.
- Снимите проверенный дамп SPI-флеш на SD-карту командой вроде `sws dump 0 0x80000 /ext/fw.bin`.

## Заметки пака

Мастер SWire (SWS) для чипов Telink TLSR — зондирование, чтение ОЗУ/регистров и дамп SPI-флеш методом bitbang с управлением через CLI-команду `sws`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/ngxson/flipper-telink)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Все приложения паков](/ru/apps/pack/)
