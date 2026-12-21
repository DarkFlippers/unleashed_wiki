---
title: "HID File Transfer"
description: "Передача файлів через USB HID (клієнтський застосунок в оригінальному репозиторії)."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Передача файлів через USB HID (клієнтський застосунок в оригінальному репозиторії).

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/hidtransfer.fap` |
| **Автор** | Kavakuo |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Передає файли через USB HID (~260 КБ/с через 6 кінцевих точок) без доступу до USB Mass Storage; потрібен Windows (PowerShell, достатньо звичайних прав) або Linux (потрібен root).
- Етап 1: відкрийте текстовий редактор на хості, запустіть BadUSB-скрипт `HIDMinimalClient` (~3 хв), збережіть і виконайте отриманий скрипт PowerShell/Bash, а потім розпакуйте й запустіть створений `.zip`.
- Етап 2: відкрийте `Apps → USB → HID File Transfer`, виберіть `Send Client` для передачі `HIDFullClient.zip`/`HIDFullClient.exe.zip` (~60 КБ/с), а потім запустіть `HIDFullClient` на ПК.
- Використовуйте `Send File` або `Receive File` (чи `Debug Send`/`Debug Receive`) для обміну файлами з хостом.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Kavakuo/HID-File-Transfer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
