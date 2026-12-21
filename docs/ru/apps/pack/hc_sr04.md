---
title: "[HC-SR] Dist. Sensor"
description: "Чтение показаний ультразвукового датчика расстояния HC-SR(04)."
pack: base
category: "GPIO"
appid: "hc_sr04"
lastUpdated: false
original: ["https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04"]
---
# [HC-SR] Dist. Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hc_sr04.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Чтение показаний ультразвукового датчика расстояния HC-SR(04).

![Скриншот [HC-SR] Dist. Sensor на Flipper Zero](/pack/screens/hc_sr04.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/hc_sr04.fap` |
| **Автор** | @xMasterX (first implementation by @Sanqui) |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите ультразвуковой датчик HC-SR04 к `5V` (контакт 1), `GND`, `TX` (контакт 13) и `RX` (контакт 14).
- Откройте `Apps → GPIO → Sensors → [HC-SR] Dist. Sensor`, чтобы видеть измерение расстояния на экране в реальном времени.

## Заметки пака

(оригинал: Sanqui) — подключение -> (5V -> VCC) / (GND -> GND) / (13\.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04)
- [← Все приложения паков](/ru/apps/pack/)
