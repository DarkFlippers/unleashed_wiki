---
title: "Marauder GUI"
description: "Приложение-компаньон для ESP32 Marauder: Wi-Fi/BT-атаки, детекторы и сетевые инструменты по UART."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Приложение-компаньон для ESP32 Marauder: Wi-Fi/BT-атаки, детекторы и сетевые инструменты по UART.

![Скриншот Marauder GUI на Flipper Zero](/pack/screens/marauder_gui.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Автор** | mel4mi |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите плату ESP32 Marauder к UART Flipper (`TX` контакт 13 → `RX` Marauder, `RX` контакт 14 → `TX` Marauder, общий `GND`; логика `3.3V` на `115200` бод без преобразователя уровней; `5V` контакт 1 для питания платы).
- Откройте `Apps → GPIO → ESP32 → Marauder GUI`, чтобы управлять последовательным CLI Marauder через меню Flipper без ввода команд вручную.
- Запускайте сканирование точек доступа с мультивыбором `Select APs`, Wi-Fi атаки (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi спам, последовательный Evil Portal/Karma, 7 режимов BLE-спама и поиск/спуфинг AirTag.
- Используйте 10 детекторов в реальном времени (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, очки Meta, BLE-скиммер, камеры Flock) и встроенный просмотрщик `.pcap`; данные сохраняются в `/ext/apps_data/marauder_gui`.

## Заметки пака

Компаньон для ESP32 Marauder с удобным меню — захват PCAP на SD-карту с просмотрщиком сохранённых .pcap, опции PMKID, GPS, разведка (Recon) и инструменты.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Все приложения паков](/ru/apps/pack/)
