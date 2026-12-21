---
title: "Simultaneous UHF RFID Reader"
description: "Многопоточный считыватель UHF RFID с поддержкой модулей M6E Nano, M7E Hecto и серии YRM1000. Считывание до 150 UHF-меток в секунду (со считывателями ThingMagic)."
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Многопоточный считыватель UHF RFID с поддержкой модулей M6E Nano, M7E Hecto и серии YRM1000. Считывание до 150 UHF-меток в секунду (со считывателями ThingMagic).

![Скриншот Simultaneous UHF RFID Reader на Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `UHF` |
| **Путь на SD** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Автор** | @RileyHaffner |
| **Версия** | `1.1.2` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите UHF-считыватель M6E Nano, M7E Hecto или YRM1000 к UART Flipper (`TX` контакт 13 / `RX` контакт 14) и `5V` (`pin 1`).
- Откройте `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, настройте `Configure` и запустите `Read` (M6E/M7E считывают до 150 меток/с и перебирают несколько меток).
- Просматривайте прокручиваемые банки EPC, TID, User и Reserved или управляйте метками в `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- Сохранённые метки хранятся в `/ext/apps_data/simultaneous_rfid_reader/`; запись TID не сработает на заблокированных метках, а функции lock/kill ограничены на M6E/M7E.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Все приложения паков](/ru/apps/pack/)
