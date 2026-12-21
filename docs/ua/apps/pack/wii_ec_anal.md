---
title: "Wii EC Analyser"
description: "Застосунок для тестування контролерів розширення Wii (Wii Extension Controllers)."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Застосунок для тестування контролерів розширення Wii (Wii Extension Controllers).

![Скриншот Wii EC Analyser на Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Автор** | @csBlueChip |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть контролер Wii Extension Controller (через адаптер WiiChuck/Nunchucky) до I2C Flipper: `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Увага: адаптери WiiChuck/Nunchucky не мають ключа поляризації — двічі перевірте орієнтацію пінів перед підключенням, щоб уникнути зворотної полярності.
- Відкрийте `Apps → GPIO → Testers → Wii EC Analyser` (заставка зникає після будь-якої кнопки або за 3.5 с), щоб тестувати й калібрувати офіційні Nunchuck і Classic Controller.
- Працюють лише контролери з підтримкою ініціалізації в обхід шифрування; на екрані очікування натисніть `Left` для заставки або `Back` для виходу.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← Усі застосунки пакетів](/ua/apps/pack/)
