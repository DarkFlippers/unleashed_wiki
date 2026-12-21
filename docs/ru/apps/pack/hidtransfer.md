---
title: "HID File Transfer"
description: "Передача данных по USB HID (клиентское приложение находится в оригинальном репозитории)."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Передача данных по USB HID (клиентское приложение находится в оригинальном репозитории).

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/hidtransfer.fap` |
| **Автор** | Kavakuo |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Передаёт файлы по USB HID (~260 КБ/с через 6 конечных точек) без доступа к USB-накопителям; требуется Windows (PowerShell, достаточно прав обычного пользователя) или Linux (нужен root).
- Этап 1: откройте текстовый редактор на хосте, запустите BadUSB-скрипт `HIDMinimalClient` (~3 мин), сохраните и выполните полученный скрипт PowerShell/Bash, затем распакуйте и запустите созданный `.zip`.
- Этап 2: откройте `Apps → USB → HID File Transfer`, выберите `Send Client` для передачи `HIDFullClient.zip`/`HIDFullClient.exe.zip` (~60 КБ/с), затем запустите `HIDFullClient` на ПК.
- Используйте `Send File` или `Receive File` (либо `Debug Send`/`Debug Receive`) для обмена файлами с хостом.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Kavakuo/HID-File-Transfer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← Все приложения паков](/ru/apps/pack/)
