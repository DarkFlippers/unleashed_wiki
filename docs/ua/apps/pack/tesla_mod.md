---
title: "Tesla Mod"
description: "Інструментарій для шини CAN автомобілів Tesla — обхід регіонального обмеження FSD, вимкнення нагадувань, панель BMS та інше. Потребує CAN-модуля."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Інструментарій для шини CAN автомобілів Tesla — обхід регіонального обмеження FSD, вимкнення нагадувань, панель BMS та інше. Потребує CAN-модуля.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Автор** | hypery11 |
| **Версія** | `2.16.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть плату розширення CAN до GPIO Flipper (`A4`, `A6`, `A7`, `B3`) та приєднайтеся до CAN-шини автомобіля.
- Відкрийте `Apps → GPIO → Tesla Mod`, виберіть `HW3` або `HW4 (FSD V14)` і користуйтеся панеллю BMS або перемикачами авто (`Hazard Lights`, `Auto Wipers Off` тощо).
- Захоплення (`.bin`, `.json`) зберігаються у `/ext/apps_data/tesla_mod/captures`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/hypery11/flipper-tesla-fsd)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Усі застосунки пакетів](/ua/apps/pack/)
