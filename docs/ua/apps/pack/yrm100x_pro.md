---
title: "YRM100X_PRO"
description: "Інструментарій для читання, запису, клонування та роботи з UHF RFID-мітками."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Інструментарій для читання, запису, клонування та роботи з UHF RFID-мітками.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UHF` |
| **Шлях на SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Автор** | @AlexeySmirnov74 |
| **Версія** | `1.7` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/yrm100x_pro) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть UHF-модуль YRM100/YRM100X через 5-дротовий USART (перехрещені `TX`/`RX` на `pin 13`/`14`, `VCC` на `pin 1` `5V`).
- Відкрийте `Apps → GPIO → UHF → YRM100X_PRO`, задайте параметри зчитувача в `Configure` і запустіть `Read (Single)`, `Read (Multi)`, `Read Full` або `Read Forever`.
- Використовуйте `Get Info Bank on Tag`, `Check TAG Rewritable` і `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`), щоб переглядати, редагувати, блокувати, знищувати або вибірково клонувати банки EPC, TID, User і Reserved.
- Запустіть `Test UMI Auto` для визначення оборотних маркерів `PC3000`/`PC3400` на підтримуваних моделях TID; функція Clone перевіряє розміри цільових банків, верифікує запис і відкочує зміни при помилці.

## Примітки пакету

Інструментарій читання, запису, клонування, блокування та знищення (kill) UHF RFID-міток для модуля YRM100X.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Усі застосунки пакетів](/ua/apps/pack/)
