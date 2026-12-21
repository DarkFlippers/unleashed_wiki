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

![Скриншот NFC Login на Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_login.fap` |
| **Автор** | Play2BReal |
| **Версия** | `1.1.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите Flipper к компьютеру по USB HID или BLE HID и откройте `Apps → NFC → NFC Login` (при первом запуске можно задать пароль AES-256-CBC, привязанный к защищённому анклаву Flipper).
- Выберите `Add NFC Card` (или импорт из `.nfc`), задайте имя, приложите метку и укажите пароль; сохранённые записи управляются в `List Cards` (хранятся в `/ext/apps_data/nfc_login`).
- Выберите `Start Scan` и приложите зарегистрированную метку для автоввода пароля; нажмите `Back` для остановки сканирования.
- В `Settings` настройте режим USB/BLE, задержки, нажатие Enter, раскладки `.kl` (`/ext/badusb/assets/layouts`) и `Active Scan` (`ON` держит поле включённым; `OFF` требует нажатия `OK` для каждого скана).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Play2BReal/NFC-Login)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Все приложения паков](/ru/apps/pack/)
