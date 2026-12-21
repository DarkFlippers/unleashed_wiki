---
title: "Hotspot Arcade"
description: "Створення офлайн-точки доступу для багатокористувацьких ігор на Wi-Fi платі ESP32 (офіційна плата розробки S2, WROOM або C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Створення офлайн-точки доступу для багатокористувацьких ігор на Wi-Fi платі ESP32 (офіційна плата розробки S2, WROOM або C5).

![Скриншот Hotspot Arcade на Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Автор** | Tarik Caramanico |
| **Версія** | `1.10.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/hotspot_arcade) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть підтримувану плату ESP32 (Official WiFi Dev Board `ESP32-S2`, `ESP32 WROOM` або `ESP32-C5`) до UART (`TX` 13 / `RX` 14) і `5V` (пін 1).
- Відкрийте `Apps → GPIO → ESP32 → Hotspot Arcade`, виберіть модель плати та запустіть відкриту Wi-Fi-точку доступу; телефони поруч підключаються через captive portal у браузері без інтернету й встановлення додатків.
- Flipper веде лобі й таблицю результатів, поки ESP32 хостить 20 браузерних ігор для телефонів (`Trivia` із пакетів на SD, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) з емодзі-аватарами та реакціями.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/tarikbc/hotspot-arcade)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hotspot_arcade)
- [← Усі застосунки пакетів](/ua/apps/pack/)
