---
title: "Volt Probe"
description: "Вольтметр, тестер запобіжників і пробник живлення для GPIO Flipper Zero. АЦП 0–2,048 В напряму, x6/x11 із зовнішнім дільником. Тест запобіжників перевіряє лише наявність напруги, а не опір. Перевірено на реальному обладнанні."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Вольтметр, тестер запобіжників і пробник живлення для GPIO Flipper Zero. АЦП 0–2,048 В напряму, x6/x11 із зовнішнім дільником. Тест запобіжників перевіряє лише наявність напруги, а не опір. Перевірено на реальному обладнанні.

![Скриншот Volt Probe на Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Автор** | Anthony Lee |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → GPIO → Testers → Volt Probe` і спершу прочитайте `Wiring & Safety`; перед використанням в авто протестуйте на відомому джерелі (наприклад, батарейці 1.5 В AA на `x1` `PA7`).
- У `Voltmeter` вибирайте вимірювальний пін кнопками `Up`/`Down` (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), діапазон кнопками `Left`/`Right` і фіксацію кнопкою `OK`.
- Діапазони: `x1` прямий (`0`–`2.048 V`, ніколи не перевищуйте `3.3 V` на піні), `x6` (дільник `10k`+`2k`, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- Для `Fuse Tester` (живлення ВИМКНЕНО, запобіжник ізольовано) підключіть `3V3` (`pin 9`) → `1k` → запобіжник → `PA7` (`pin 2`) зі стягувальним резистором `10k` на `GND` (перевірка напруги, не опору).
- Використовуйте `Power Probe` лише для слабкострумових виходів `5V`/`3.3V`/`PB2` (піни 3.3V макс. 20 мА; не здатні живити мотори чи лампи).

## Примітки пакету

GPIO-вольтметр (0–2,048 В напряму, дільник x6/x11), тестер запобіжників і пробник живлення 5 В/3,3 В/PB2 + виправлення виходу, АЦП/GPIO та інтерфейсу.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Leeak82/Volt-Probe)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Усі застосунки пакетів](/ua/apps/pack/)
