---
title: "NFC Login"
description: "Вхід у систему на ПК за NFC-міткою через USB HID або BLE HID."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Вхід у систему на ПК за NFC-міткою через USB HID або BLE HID.

![Скриншот NFC Login на Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_login.fap` |
| **Автор** | Play2BReal |
| **Версія** | `1.1.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть Flipper до комп'ютера через USB HID або BLE HID і відкрийте `Apps → NFC → NFC Login` (перший запуск пропонує опціональний пароль AES-256-CBC, прив'язаний до захищеного анклава Flipper).
- Виберіть `Add NFC Card` (або імпортуйте з `.nfc`), назвіть запис, прикладіть мітку та задайте пароль; керуйте збереженими записами в `List Cards` (зберігаються у `/ext/apps_data/nfc_login`).
- Виберіть `Start Scan` і прикладайте зареєстровану мітку для автовведення пароля; натисніть `Back`, щоб зупинити сканування.
- У `Settings` перемикайте режим USB/BLE, налаштовуйте затримки, натискання Enter, розкладки `.kl` (`/ext/badusb/assets/layouts`) або `Active Scan` (`ON` тримає поле постійно активним; `OFF` вимагає натискання `OK` для кожного сканування).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Play2BReal/NFC-Login)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Усі застосунки пакетів](/ua/apps/pack/)
