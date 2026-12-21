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

![Скриншот Pot Tester на Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Автор** | Enlighten Tech |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть ізольований знеструмлений потенціометр до піна `6` (`PB2`, крайній/VCC), піна `7` (`PC3`, повзунок) і піна `8` (`GND`, крайній/GND) — ніколи не подавайте зовнішню напругу та не підключайте заживлені чи цифрові модулі.
- Відкрийте `Apps → GPIO → Testers → Pot Tester` і двічі натисніть `OK` у головному меню для схеми підключення (`Left`/`Right` перегортає довідку).
- Виберіть `Live Test` (фіксація крайніх положень, поточна позиція/АЦП; утримання `OK` перекалібровує), `Sweep Analysis` (3 рівномірні проходи по 3–5 с для пошуку проблемних зон) або `Identify Pot` (крайні точки + середина для опору й характеристики).
- Для `Calibration` від'єднайте потенціометр, підключіть резистор `4.7`, `10`, `22` або `47 kΩ` між пінами `6`+`7` (з'єднаними) та піном `8` і зафіксуйте значення; зберігається у `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Примітки пакету

Тестер пасивних потенціометрів (PB2 pull-up + PC3 ADC) — індикатор положення в реальному часі, 3-прохідний аналіз, визначення опору/характеристики та калібрування еталонним резистором.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/gbhobbytech/flipper-pot-tester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Усі застосунки пакетів](/ua/apps/pack/)
