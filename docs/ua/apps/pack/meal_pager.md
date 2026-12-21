---
title: "Restaurant Pager Trigger"
description: "Викликає ресторанні пейджери методом перебору — корисно для перевірки працездатності пристроїв."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Викликає ресторанні пейджери методом перебору — корисно для перевірки працездатності пристроїв.

![Скриншот Restaurant Pager Trigger на Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Автор** | leedave |
| **Версія** | `1.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Restaurant Pager Trigger`; у `Settings` виберіть один `Pager Type:`, `Signal Repeat` (`1`–`10`; `0` нічого не надсилає), `First/Last Station` (рекомендовано ≤10) і `First/Last Pager` (зазвичай `0`–`31`).
- Виберіть `Send Data`, щоб надіслати виклики по всьому діапазону (підтримується `5V` GPIO пін 1 для зовнішніх RF-плат); блимає жовтий світлодіод — генерація кодів, блимає фіолетовий — передача.
- Тримайте діапазони станцій і пейджерів невеликими, щоб згенеровані сигнали не вичерпали ОЗП; дані застосунку й `.sub`-файли зберігаються у `/ext/apps_data/meal_pager` і `/ext/subghz`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/leedave/flipper-zero-meal-pager)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Усі застосунки пакетів](/ua/apps/pack/)
