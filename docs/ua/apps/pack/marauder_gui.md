---
title: "Marauder GUI"
description: "Застосунок-компаньйон для ESP32 Marauder — атаки Wi-Fi/BT, детектори та мережеві інструменти через UART."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Застосунок-компаньйон для ESP32 Marauder — атаки Wi-Fi/BT, детектори та мережеві інструменти через UART.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Автор** | mel4mi |
| **Версія** | `1.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть плату ESP32 із прошивкою Marauder через UART (`TX` 13 / `RX` 14) і 5V (пін 1).
- Відкрийте `Apps → GPIO → ESP32 → Marauder GUI` для доступу до меню атак Wi-Fi/BT, детекторів, PMKID, Recon, GPS і Tools.
- Зберігайте дампи `.pcap` на SD-карту й переглядайте їх у вбудованому переглядачі `.pcap`; дані застосунку зберігаються у `/ext/apps_data/marauder_gui`.

## Примітки пакету

Меню-інтерфейс для ESP32 Marauder — захоплення PCAP на SD-карту з переглядачем збережених .pcap, параметри PMKID, GPS, меню Recon та Tools.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Усі застосунки пакетів](/ua/apps/pack/)
