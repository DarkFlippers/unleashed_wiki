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

- Подключите плату ESP32 с прошивкой Marauder через UART (`TX` 13 / `RX` 14) и 5V (контакт 1).
- Откройте `Apps → GPIO → ESP32 → Marauder GUI` для доступа к меню Wi-Fi/BT-атак, детекторов, PMKID, Recon, GPS и Tools.
- Сохраняйте захваты `.pcap` на SD-карту и просматривайте их во встроенном просмотрщике `.pcap`; данные приложения хранятся в `/ext/apps_data/marauder_gui`.

## Заметки пака

Компаньон для ESP32 Marauder с удобным меню — захват PCAP на SD-карту с просмотрщиком сохранённых .pcap, опции PMKID, GPS, разведка (Recon) и инструменты.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Все приложения паков](/ru/apps/pack/)
