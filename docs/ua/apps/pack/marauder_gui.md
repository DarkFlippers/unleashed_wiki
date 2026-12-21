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

![Скриншот Marauder GUI на Flipper Zero](/pack/screens/marauder_gui.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть плату ESP32 Marauder до UART Flipper (`TX` пін 13 → Marauder `RX`, `RX` пін 14 → Marauder `TX`, спільний `GND`; логіка `3.3V` на `115200` бод без перетворювача рівнів; `5V` пін 1, якщо живите плату від Flipper).
- Відкрийте `Apps → GPIO → ESP32 → Marauder GUI`, щоб керувати серійним CLI Marauder через меню Flipper без ручного введення команд.
- Запускайте сканування точок доступу з мультивибором `Select APs`, Wi-Fi-атаки (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi Spam, серійний Evil Portal/Karma, 7 режимів BLE-спаму та пошук/спуфінг AirTag.
- Використовуйте 10 живих детекторів (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, окуляри Meta, BLE-скімер, камери Flock) і вбудований переглядач `.pcap`; дані зберігаються в `/ext/apps_data/marauder_gui`.

## Примітки пакету

Меню-інтерфейс для ESP32 Marauder — захоплення PCAP на SD-карту з переглядачем збережених .pcap, параметри PMKID, GPS, меню Recon та Tools.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Усі застосунки пакетів](/ua/apps/pack/)
