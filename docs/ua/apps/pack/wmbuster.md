---
title: "wM-Buster"
description: "Приймач EU wM-Bus: T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, драйвери виробників. Лише прийом (RX-only)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Приймач EU wM-Bus: T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, драйвери виробників. Лише прийом (RX-only).

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Автор** | wm-buster |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Відкрийте `Apps → Sub-GHz → Sensors → wM-Buster`, налаштуйте `Mode` (T1/C1/T+C/S1), `Filter`, `Sort by` і `Module` у `Settings`, а потім запустіть `Scan` (лише приймання).
- Додайте ключі AES-128 mode 5 у `Keys` та увімкніть `Log to SD`, щоб зберігати захоплення у `/ext/apps_data/wmbuster`.
- За бажанням підключіть зовнішнє радіо через `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` із `5V GPIO (pin 1)`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/i12bp8/wmbuster)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Усі застосунки пакетів](/ua/apps/pack/)
