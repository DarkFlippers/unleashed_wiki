---
title: "Flipper Wedge"
description: "Считывает RFID/NFC-метки и вводит их UID как HID-клавиатура через USB или Bluetooth. Поддерживает 5 режимов сканирования и текстовые NDEF-записи."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Считывает RFID/NFC-метки и вводит их UID как HID-клавиатура через USB или Bluetooth. Поддерживает 5 режимов сканирования и текстовые NDEF-записи.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Автор** | Dangerous Things |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipper_wedge) |

## Как пользоваться

- Откройте `Apps → Tools → Flipper Wedge`, зайдите в `Settings` и выберите `Output:` (USB или Bluetooth через `Pair Bluetooth...`), а также `KB Layout:`.
- Выберите один из 5 режимов сканирования (`Start Mode:`) и приложите метку NFC или RFID, чтобы ввести её UID или NDEF-текст как с HID-клавиатуры.
- Настройте `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:` и `Log to SD:` (логи сохраняются в `/ext/apps_data/flipper_wedge/scan_log.txt`; раскладки — в `layouts/`).

## Заметки пака

Чтение NFC/RFID-меток и ввод UID как HID-клавиатура через USB или BT.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/DangerousThings/flipper-wedge)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Все приложения паков](/ru/apps/pack/)
