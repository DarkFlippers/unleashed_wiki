---
title: "Flashlight"
description: "Подає 3,3 В на пін 7/C3 після натискання OK і залишає живлення увімкненим після виходу із застосунку."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Подає 3,3 В на пін 7/C3 після натискання OK і залишає живлення увімкненим після виходу із застосунку.

![Скриншот Flashlight на Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/flashlight.fap` |
| **Автор** | @xMasterX |
| **Версія** | `1.3` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/flashlight) |

## Як користуватися

- Підключіть зовнішній світлодіод між піном 7 Flipper (`C3`) для `+` і піном `GND`.
- Відкрийте `Apps → GPIO → Flashlight` і натисніть `OK`, щоб подати 3.3V на пін 7 (`C3`); живлення залишається увімкненим навіть після виходу із застосунку.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xMasterX/flipper-flashlight)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flashlight)
- [← Усі застосунки пакетів](/ua/apps/pack/)
