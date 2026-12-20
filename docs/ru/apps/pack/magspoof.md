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

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Автор** | Zachary Weiss |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/magspoof) |

## Как пользоваться

- Подключите катушку/драйвер MagSpoof (или считыватель) к настраиваемым контактам GPIO Flipper и при необходимости к 5V (контакт 1).
- Поместите файлы дорожек магнитных карт в `/ext/mag` или `/ext/magspoof`, затем откройте `Apps → GPIO → MagSpoof`.
- Настройте `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat` и `Interpacket`, затем выберите `Emulate`.

## Заметки пака

Режим чтения от hummusec + исправления GPIO и питания.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/zacharyweiss/magspoof_flipper)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Все приложения паков](/ru/apps/pack/)
