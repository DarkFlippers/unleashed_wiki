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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Flipper Wedge`, зайдіть у `Settings` і виберіть `Output:` (USB HID, Bluetooth через `Pair Bluetooth...` або одночасний подвійний вивід) та міжнародну розкладку `KB Layout:` (із `layouts/`).
- Виберіть один із 5 варіантів `Start Mode:` (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID` або `RFID + NFC`) і прикладіть мітку, щоб ввести її UID або текстовий запис NDEF.
- Підтримує `125 kHz` RFID (EM4100, HID Prox, Indala) і `13.56 MHz` NFC (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Type 2/4/5).
- Налаштуйте `Byte Delimiter:` (пробіл, двокрапка, дефіс, без роздільника), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), рівень вібрації та `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Примітки пакету

Читання NFC/RFID-міток і введення UID як HID-клавіатура через USB або BT.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/DangerousThings/flipper-wedge)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Усі застосунки пакетів](/ua/apps/pack/)
