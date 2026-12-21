---
title: "MIFARE Classic Editor"
description: "Приложение для просмотра и редактирования файлов MIFARE Classic .nfc."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Приложение для просмотра и редактирования файлов MIFARE Classic .nfc.

![Скриншот MIFARE Classic Editor на Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | NFC |
| **Подпапка** | `MIFARE` |
| **Путь на SD** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Автор** | TollyH |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/mfc_editor) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → MIFARE → MIFARE Classic Editor` и загрузите сохранённый дамп `.nfc` MIFARE Classic Mini (0.3K), 1K или 4K (4- или 7-байтный UID).
- Просматривайте данные по секторам и блокам для правки сырых блоков или отдельных полей (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`).
- На картах с 4-байтным UID используйте встроенную проверку `BCC` для выявления и исправления неверного байта BCC; если существует теневой файл эмуляции `.shd`, выберите редактирование `.nfc` или `.shd`.
- Значения в скобках у битов доступа показывают ожидаемые проверочные биты и автоисправляются при правке; неверные биты блокируют весь сектор на реальной карте, а читаемый `Key B` не подходит для аутентификации.

## Заметки пака

Редактирование дампов прямо на Flipper.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mfc_editor)
- [← Все приложения паков](/ru/apps/pack/)
