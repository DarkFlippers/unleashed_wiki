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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Flipper Wedge`, зайдите в `Settings` и выберите `Output:` (USB HID, Bluetooth через `Pair Bluetooth...` или одновременный двойной вывод), а также раскладку `KB Layout:` (из `layouts/`).
- Выберите один из 5 режимов `Start Mode:` (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID` или `RFID + NFC`) и поднесите метку для ввода её UID или текста NDEF.
- Поддерживает RFID `125 kHz` (EM4100, HID Prox, Indala) и NFC `13.56 MHz` (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Type 2/4/5).
- Настройте `Byte Delimiter:` (пробел, двоеточие, дефис, нет), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), уровень вибрации и `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Заметки пака

Чтение NFC/RFID-меток и ввод UID как HID-клавиатура через USB или BT.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/DangerousThings/flipper-wedge)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Все приложения паков](/ru/apps/pack/)
