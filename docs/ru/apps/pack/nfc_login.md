---
title: "NFC Login"
description: "Вход на ПК по NFC-метке через USB HID или BLE HID."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Вход на ПК по NFC-метке через USB HID или BLE HID.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_login.fap` |
| **Автор** | Play2BReal |
| **Версия** | `1.1.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите Flipper Zero к компьютеру по USB HID или BLE HID, затем откройте `Apps → NFC → NFC Login`.
- Используйте `Add NFC Card` для добавления метки, просматривайте список в `List Cards` и выбирайте `Start Scan` для входа при прикладывании зарегистрированной метки.
- Настройте поведение в `Settings`; раскладки клавиатуры `.kl` загружаются из `/ext/badusb/assets/layouts`, а данные приложения хранятся в `/ext/apps_data/nfc_login`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/Play2BReal/NFC-Login)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Все приложения паков](/ru/apps/pack/)
