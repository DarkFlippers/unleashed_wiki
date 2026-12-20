---
title: "Seos Compatible"
description: "Считыватель и эмулятор, совместимый с картами Seos."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Считыватель и эмулятор, совместимый с картами Seos.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Подпапка** | `Access` |
| **Путь на SD** | `/ext/apps/NFC/Access/seos.fap` |
| **Автор** | bettse |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/seos) |

## Как пользоваться

- Откройте `Apps → NFC → Access → Seos Compatible` и выберите `Read NFC`, `Start BLE Reader`, `Saved` или `Saved (Seader)`.
- Выполните `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` или `Inspect` для загруженных учётных данных.
- Для внешнего оборудования подключите `UART (TX 13 / RX 14)` или `LPUART (C0 / C1)` с `5V GPIO (pin 1)`; файлы Seader `.txt` загружаются из `/ext/apps_data/seader`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/bettse/seos_compatible)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Все приложения паков](/ru/apps/pack/)
