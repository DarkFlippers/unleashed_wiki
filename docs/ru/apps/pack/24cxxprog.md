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

![Скриншот 24Cxx Programmer на Flipper Zero](/pack/screens/24cxxprog.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите I2C EEPROM 24Cxx к контактам Flipper `C0` (`SCL`), `C1` (`SDA`), `3.3V` и `GND`.
- Откройте `Apps → GPIO → Programmers → 24Cxx Programmer`, чтобы читать память (прокручиваемый hex-просмотрщик), записывать отдельные адреса или стирать данные побайтно, постранично или целиком.
- Создавайте и восстанавливайте дампы `.bin` и `.rom` в `/ext/24cxxprog` с отображением прогресса в реальном времени.
- Настройте I2C-адрес (`0x50`–`0x57`), автоматический/ручной объём памяти (`1KB`–`64KB`+) и размер страницы (`8`–`256` байт); настройки сохраняются между запусками.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/kamylwnb/24cxxprog)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Все приложения паков](/ru/apps/pack/)
