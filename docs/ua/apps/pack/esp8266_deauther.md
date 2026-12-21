---
title: "[ESP8266] Deauther"
description: "Інтерфейс для модуля DSTIKE Deauther на базі ESP8266."
pack: base
category: "GPIO"
appid: "esp8266_deauther"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth"]
---
# [ESP8266] Deauther

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_deauther.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Інтерфейс для модуля DSTIKE Deauther на базі ESP8266.

![Скриншот [ESP8266] Deauther на Flipper Zero](/pack/screens/esp8266_deauther.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP8266` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP8266/esp8266_deauther.fap` |
| **Автор** | @SequoiaSan & @xMasterX |
| **Версія** | `1.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть плату DSTIKE Deauther або Wemos D1 Mini (прошиту сумісним `.bin` для ESP8266) до UART Flipper (`TX` 13 / `RX` 14) і `5V` (пін 1).
- Відкрийте `Apps → GPIO → ESP8266 → [ESP8266] Deauther`, щоб сканувати Wi-Fi-мережі та запускати атаки деавтентифікації.
- Керування: `Up`/`Down` переміщує списком (утримання прокручує безперервно), `OK` вибирає, `Back` піднімається на рівень вище, а довге натискання `Back` закриває застосунок.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/gpio/esp32)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← Усі застосунки пакетів](/ua/apps/pack/)
