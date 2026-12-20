---
title: "FN Tester"
description: "Тестер фіскальних накопичувачів (ФН/ФН-М) російських касових апаратів."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестер фіскальних накопичувачів (ФН/ФН-М) російських касових апаратів.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Автор** | Igor Danilov |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/fn_test) |

## Як користуватися

- Відкрийте `Apps → GPIO → Testers → FN Tester` і за схемою на екрані підключіть фіскальний накопичувач ФН/ФН-М через UART (`TX` 13 / `RX` 14) або LPUART (`C0`/`C1`).
- Перевіряйте ідентифікатор накопичувача, фіскальний статус і лічильники ресурсу на екрані; налаштування зберігаються у `/ext/apps_data/fn_test/settings.txt`.

## Примітки пакету

Стендовий тестер фіскальних накопичувачів (ФН/ФН-М) через UART — ідентифікація, фіскальний статус, лічильники ресурсу та схема підключення на екрані.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/polarikus/flipper-zero_fn_tester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Усі застосунки пакетів](/ua/apps/pack/)
