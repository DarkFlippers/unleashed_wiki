---
title: "Zero Buster"
description: "Утилита USB-клавиатуры и последовательного обмена данными со встроенными пресетами скриптов."
pack: extra
category: "USB"
appid: "zero_buster"
lastUpdated: false
original: ["https://github.com/Racso/fzero-apps/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zero_buster"]
---
# Zero Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/zero_buster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Утилита USB-клавиатуры и последовательного обмена данными со встроенными пресетами скриптов.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/zero_buster.fap` |
| **Автор** | Javier Julve (@DonJulve) |
| **Версия** | `1.3` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/racso_zero) |

## Как пользоваться

- Подключите Flipper Zero по USB и откройте `Apps → USB → Zero Buster` для запуска встроенных пресетов HID-клавиатуры и последовательного порта.
- Поместите свои скрипты в `/ext/apps_data/zero_buster/payloads` или отредактируйте `custom_hid.txt`; собранные результаты сохраняются в `loot/`.
- Файлы раскладок клавиатуры (`.kl`) загружаются из `/ext/badusb/assets/layouts`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Racso/fzero-apps/tree/main)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zero_buster)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/racso_zero)
- [← Все приложения паков](/ru/apps/pack/)
