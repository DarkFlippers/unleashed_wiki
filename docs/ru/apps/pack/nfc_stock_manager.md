---
title: "NFC Stock Manager"
description: "Учёт и управление инвентарём с помощью NFC-меток."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Учёт и управление инвентарём с помощью NFC-меток.

![Скриншот NFC Stock Manager на Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Автор** | Endika |
| **Версия** | `0.1.7` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/nfc_stock_manager) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → NFC Stock Manager` и выберите `Scan tag`, чтобы открыть существующую позицию по UID (правка остатка, минимума и локации) или создать новую.
- Откройте `Inventory` для просмотра, `Edit` или `Delete` позиций, либо используйте `Reset stock to 0` / `Clear all inventory` для сброса склада.
- В `Settings → Select warehouse` доступны `New database`, `Switch existing` и `Rename current` для файлов `.bin` в `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Запустите `Settings → Export CSV` для экспорта активной базы склада в `.csv`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Endika/flipper-nfc-stock)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nfc_stock_manager)
- [← Все приложения паков](/ru/apps/pack/)
