---
title: "Scope"
description: "Осциллограф: подайте сигнал напряжением от 0 до 2,5 В на пин 16/PC0 и землю на пин 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Осциллограф: подайте сигнал напряжением от 0 до 2,5 В на пин 16/PC0 и землю на пин 18/GND.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Автор** | anfractuosity |
| **Версия** | `0.4` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipperscope) |

## Как пользоваться

- Подайте входной сигнал (от 0V до 2.5V макс.) на контакт 16 (`PC0`) и подключите землю к контакту 18 (`GND`).
- Откройте `Apps → GPIO → Testers → Scope`, настройте `Time period`, `Scale`, `FFT window` и `Measurement` в `Setup`, затем выберите `Run`.

## Заметки пака

Исправлены проблемы с furi_bus от @xMasterX.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/anfractuosity/flipperscope)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Все приложения паков](/ru/apps/pack/)
