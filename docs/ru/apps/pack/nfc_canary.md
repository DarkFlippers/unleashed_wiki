---
title: "NFC Canary"
description: "Пассивный детектор NFC-скимминга: подаёт сигнал тревоги, когда считыватель опрашивает устройство."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Пассивный детектор NFC-скимминга: подаёт сигнал тревоги, когда считыватель опрашивает устройство.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Автор** | antitree |
| **Версия** | `0.2` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → NFC → NFC Canary` и оставьте Flipper Zero там, где нужно отслеживать активные NFC-считыватели.
- Приложение подаст сигнал тревоги при опросе устройства внешним считывателем; события записываются в `/ext/apps_data/nfc_canary/events.csv`.

## Заметки пака

Пассивный детектор NFC-скимминга — срабатывает при обращении считывателя к устройству.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/antitree/nfc_canary)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Все приложения паков](/ru/apps/pack/)
