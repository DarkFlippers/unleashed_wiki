---
title: "TPMS Reader"
description: "Використовує Sub-GHz та RFID для зчитування або активації датчиків тиску в шинах TPMS."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Використовує Sub-GHz та RFID для зчитування або активації датчиків тиску в шинах TPMS.

![Скриншот TPMS Reader на Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Автор** | @wosk |
| **Версія** | `2.0` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/tpms) |

## Як користуватися

- Відкрийте `Apps → Sub-GHz → Sensors → TPMS Reader`, виберіть `Read TPMS` і налаштуйте `Frequency:`, `Hopping:` або `Modulation:` (FSK/OOK) для приймання пакетів датчиків.
- Для нерухомих датчиків виберіть `Relearn` (або `Relearn 125kHz`), піднесіть задню панель Flipper Zero до ніпеля й натисніть `Right` для 1-секундного імпульсу пробудження 125 kHz.
- Використовуйте `Lock Keyboard` під час моніторингу (для зовнішніх Sub-GHz модулів підтримується `5V GPIO (pin 1)`).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/wosk/flipperzero-tpms)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/tpms)
- [← Усі застосунки пакетів](/ua/apps/pack/)
