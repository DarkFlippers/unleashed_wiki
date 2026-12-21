---
title: "WHC SWIO Flasher"
description: "Отладчик и программатор для микроконтроллеров WCH CH32V003."
pack: extra
category: "GPIO"
appid: "wch_swio_flasher"
lastUpdated: false
original: ["https://github.com/sukvojte/wch_swio_flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wch_swio_flasher"]
---
# WHC SWIO Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wch_swio_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Отладчик и программатор для микроконтроллеров WCH CH32V003.

![Скриншот WHC SWIO Flasher на Flipper Zero](/pack/screens/wch_swio_flasher.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/wch_swio_flasher.fap` |
| **Автор** | Vojtech Suk |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/wch_swio_flasher) |

## Как пользоваться

- Откройте `Apps → GPIO → Programmers → WHC SWIO Flasher` и проверьте `Wiring` для подключения чипа WCH CH32V003 к `C0` (контакт 16) и `C1` (контакт 15).
- Используйте `Get chip info`, `Erase chip`, `Write chip`, `Flash CH32Vxx` с файлами прошивки `.bin` или `Start debugger`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/sukvojte/wch_swio_flasher)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wch_swio_flasher)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/wch_swio_flasher)
- [← Все приложения паков](/ru/apps/pack/)
