---
title: "MagSpoof"
description: "Бездротова передача даних магнітної смуги."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Бездротова передача даних магнітної смуги.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Автор** | Zachary Weiss |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/magspoof) |

## Як користуватися

- Підключіть котушку/драйвер передачі MagSpoof (або зчитувач) до налаштовуваних пінів GPIO Flipper і за потреби 5V (пін 1).
- Помістіть файли доріжок магнітної смуги до `/ext/mag` або `/ext/magspoof`, а потім відкрийте `Apps → GPIO → MagSpoof`.
- Налаштуйте `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat` і `Interpacket`, після чого виберіть `Emulate`.

## Примітки пакету

Режим читання від hummusec + виправлення GPIO та живлення.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/zacharyweiss/magspoof_flipper)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Усі застосунки пакетів](/ua/apps/pack/)
