---
title: "Flipper Wedge"
description: "Зчитує RFID/NFC-мітки та вводить їхні UID як HID-клавіатура через USB або Bluetooth. Підтримує 5 режимів сканування та текстові записи NDEF."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Зчитує RFID/NFC-мітки та вводить їхні UID як HID-клавіатура через USB або Bluetooth. Підтримує 5 режимів сканування та текстові записи NDEF.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Автор** | Dangerous Things |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipper_wedge) |

## Як користуватися

- Відкрийте `Apps → Tools → Flipper Wedge`, перейдіть у `Settings` і виберіть `Output:` (USB або Bluetooth через `Pair Bluetooth...`) та `KB Layout:`.
- Виберіть один із 5 режимів сканування (`Start Mode:`) і прикладіть NFC- або RFID-мітку, щоб ввести її UID чи текстовий запис NDEF як HID-клавіатура.
- Налаштуйте `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:` і `Log to SD:` (логи зберігаються у `/ext/apps_data/flipper_wedge/scan_log.txt`, розкладки — у `layouts/`).

## Примітки пакету

Читання NFC/RFID-міток і введення UID як HID-клавіатура через USB або BT.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/DangerousThings/flipper-wedge)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Усі застосунки пакетів](/ua/apps/pack/)
