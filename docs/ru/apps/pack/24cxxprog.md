---
title: "24Cxx Programmer"
description: "Программатор EEPROM 24Cxx по I2C с функциями чтения, записи, стирания, снятия и восстановления дампа."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Программатор EEPROM 24Cxx по I2C с функциями чтения, записи, стирания, снятия и восстановления дампа.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Автор** | @Dr.Mosfet |
| **Версия** | `2.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/24cxxprog) |

## Как пользоваться

- Подключите I2C EEPROM-микросхему 24Cxx к Flipper: `C0` (`SCL`), `C1` (`SDA`), `3.3V` и `GND`.
- Откройте `Apps → GPIO → Programmers → 24Cxx Programmer`, чтобы считывать, записывать, стирать, дампить или восстанавливать файлы `.bin` и `.rom` в `/ext/24cxxprog`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/kamylwnb/24cxxprog)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Все приложения паков](/ru/apps/pack/)
