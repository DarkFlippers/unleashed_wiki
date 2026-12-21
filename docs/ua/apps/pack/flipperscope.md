---
title: "Scope"
description: "Осцилограф — подайте сигнал на пін 16/PC0 (напруга від 0 В до 2,5 В), а землю на пін 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Осцилограф — подайте сигнал на пін 16/PC0 (напруга від 0 В до 2,5 В), а землю на пін 18/GND.

![Скриншот Scope на Flipper Zero](/pack/screens/flipperscope.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Автор** | anfractuosity |
| **Версія** | `0.4` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipperscope) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть вхідний сигнал (від `0V` до макс. `2.5V`) до піна 16 (`PC0`), а землю — до піна 18 (`GND`).
- Відкрийте `Apps → GPIO → Testers → Scope`, налаштуйте `Time period`, `Scale`, `FFT window` і `Measurement` у `Setup`, а потім виберіть `Run`.
- Натискайте `OK` для паузи/відновлення живого графіка; вимірює частоту (Гц), мінімальну/максимальну напругу й `Vpp`, а також виконує спектральний аналіз FFT.
- Збережені захоплення `.dat` містять сирі 16-бітні беззнакові вибірки АЦП little-endian (`<H`), які перетворюються за формулою `(raw / 2500) * 2.5 V`.

## Примітки пакету

Виправлено проблеми з furi_bus від @xMasterX.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/anfractuosity/flipperscope)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Усі застосунки пакетів](/ua/apps/pack/)
