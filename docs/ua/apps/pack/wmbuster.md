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

![Скриншот wM-Buster на Flipper Zero](/pack/screens/wmbuster.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Sensors → wM-Buster`, щоб пасивно прослуховувати європейські лічильники wireless M-Bus 868 МГц (виключно режим прийому RX; використовуйте лише на власних лічильниках).
- Налаштуйте `Mode` (типово `T+C` декодує T1 і C1, або `T1`/`C1`/`S1`), `Filter`, `Sort by` і `Module` у `Settings`, а потім запустіть `Scan`.
- Виберіть будь-який лічильник у списку RSSI/пакетів, щоб переглянути розпарсені значення EN 13757-3, сирий hex і статистику кадрів.
- Додайте ключі AES-128 mode 5 у `Keys` (або покладіть `keys.csv` на SD) та увімкніть `Log to SD` для збереження телеграм у `/ext/apps_data/wmbuster/` під `wmbusmeters`/`rtl_433`.
- Опціональний зовнішній CC1101 підключається через `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) і `5V` (`pin 1`).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/i12bp8/wmbuster)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Усі застосунки пакетів](/ua/apps/pack/)
