---
title: "[TEA5767] FM Radio"
description: "Налаштування та керування зовнішнім I2C FM-радіоприймачем TEA5767 із Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Налаштування та керування зовнішнім I2C FM-радіоприймачем TEA5767 із Flipper Zero.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Автор** | coolshrimp |
| **Версія** | `0.8` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/hangman) |

## Як користуватися

- Підключіть зовнішній FM-радіомодуль TEA5767 до I2C-пінів Flipper (`C0` SCL / `C1` SDA).
- Відкрийте `Apps → GPIO → [TEA5767] FM Radio`, задайте `Freq (MHz)` і `Volume` у `Config`, а потім виберіть `Listen Now`.
- Використовуйте `Left`/`Right` для пошуку станцій, `Up`/`Down` для перемикання пресетів і `OK` для вимкнення/увімкнення звуку.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Усі застосунки пакетів](/ua/apps/pack/)
