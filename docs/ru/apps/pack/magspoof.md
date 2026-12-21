---
title: "MagSpoof"
description: "Беспроводная эмуляция передачи данных магнитной полосы."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Беспроводная эмуляция передачи данных магнитной полосы.

![Скриншот MagSpoof на Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Автор** | Zachary Weiss |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/magspoof) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите плату передатчика MagSpoof с H-мостом и катушкой (например, Multi Pass, flipspoof, Electronic Cats Magspoof; только эмуляция, без чтения) к контактам GPIO `A7`, `A6`, `A4` (переназначаются) и `5V` (контакт 1) при необходимости.
- При первом запуске создаётся `/ext/apps_data/magspoof/` с примерами шаблонов `.mag` (также читает `/ext/mag` и `/ext/magspoof`); откройте `Apps → GPIO → MagSpoof`.
- Настройте `Input pin`, `Output pin`, `TX via` (GPIO или экспериментальные встроенные RFID/NFC/RF/Piezo), `Clock`, `Track`, `Reverse`, `Repeat` и `Interpacket`, затем выберите `Emulate`.
- Поднесите угол катушки непосредственно к считывающей головке ридера и подбирайте угол/глубину при работе с экранированными считывателями.

## Заметки пака

Режим чтения от hummusec + исправления GPIO и питания.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/zacharyweiss/magspoof_flipper)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Все приложения паков](/ru/apps/pack/)
