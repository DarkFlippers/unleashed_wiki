---
title: "VK Thermo"
description: "Зчитування температури з імплантів VivoKey Thermo або Temptress через NFC. Підтримує датчики TMP112/117/119, відстеження кількох пристроїв, історію та графіки."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Зчитування температури з імплантів VivoKey Thermo або Temptress через NFC. Підтримує датчики TMP112/117/119, відстеження кількох пристроїв, історію та графіки.

![Скриншот VK Thermo на Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/vk_thermo.fap` |
| **Автор** | VivoKey Technologies |
| **Версія** | `1.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → VK Thermo` (безперервне сканування запускається автоматично) і прикладіть NFC-антену до імпланта ISO15693 VivoKey Thermo або Temptress.
- На екрані Scan: `Left` відкриває Graph, `OK` відкриває Log, `Right` відкриває Settings (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` виходить.
- У Log/Graph: `Left`/`Right` перемикає відстежувані UID; утримуйте `OK` у Log для очищення історії або натисніть `OK` у Graph для перемикання режиму порівняння.
- Показники автоматично експортуються за UID у `/ext/apps_data/vk_thermo/<UID>.csv` (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Примітки пакету

Зчитування температури з імплантів VivoKey Thermo через ISO15693 NFC.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/VivoKey/vkthermo-flipper)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← Усі застосунки пакетів](/ua/apps/pack/)
