---
title: "Pot Tester"
description: "Тестування пасивних потенціометрів та аналіз їхньої електричної характеристики."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестування пасивних потенціометрів та аналіз їхньої електричної характеристики.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Автор** | Enlighten Tech |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть пасивний потенціометр до пінів Flipper `B2` (пін 6, підтяжка), `C3` (пін 7, АЦП) і GND.
- Відкрийте `Apps → GPIO → Testers → Pot Tester`, щоб бачити шкалу положення наживо, виконати 3-прохідний аналіз і визначити опір та характеристику.
- Відкалібруйте за еталонним резистором; дані калібрування зберігаються в `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Примітки пакету

Тестер пасивних потенціометрів (PB2 pull-up + PC3 ADC) — індикатор положення в реальному часі, 3-прохідний аналіз, визначення опору/характеристики та калібрування еталонним резистором.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/gbhobbytech/flipper-pot-tester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Усі застосунки пакетів](/ua/apps/pack/)
