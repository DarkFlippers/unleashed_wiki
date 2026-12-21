---
title: "BadUSB MSC"
description: "Скрипты BadUSB и изолированный USB-накопитель (Mass Storage)."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Скрипты BadUSB и изолированный USB-накопитель (Mass Storage).

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/badusb_msc.fap` |
| **Автор** | ZombieDolphin |
| **Версия** | `0.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Поместите DuckyScript-скрипты `.txt` в `/ext/badusb` и откройте `Apps → USB → BadUSB MSC`, чтобы запускать HID-клавиатуру одновременно с постоянным виртуальным диском FAT16 на 8 МиБ (`drive.img`, метка `BADUSBMSC` в Windows).
- В разделе `BadUSB` выберите скрипт и настройте раскладку клавиатуры (55 раскладок `.kl` устанавливаются автоматически без перезаписи пользовательских), USB-идентификатор или транспорт USB/BLE HID (MSC-диск работает только по USB).
- Используйте `Files` для просмотра и управления локальными файлами на изолированном томе FAT16; данные приложения хранятся в `/ext/apps_data/badusb_msc`.
- Безопасно извлеките `BADUSBMSC` на хосте перед закрытием приложения или отключением USB, чтобы не повредить виртуальный диск.

## Заметки пака

Комбинированный USB HID BadUSB + изолированный FAT16 USB Mass Storage со встроенным файловым менеджером. Исправления RAM/OOM, стабильности USB HID/MSC, перемонтирования FAT16, `assets/layouts` и настраиваемого имени накопителя от @xMasterX.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Все приложения паков](/ru/apps/pack/)
