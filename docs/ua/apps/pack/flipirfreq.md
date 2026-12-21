---
title: "FlipIRFreq"
description: "Передача ІЧ-сигналів у режимі несучої частоти або низькочастотних імпульсів (пакетний або безперервний вивід)."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Передача ІЧ-сигналів у режимі несучої частоти або низькочастотних імпульсів (пакетний або безперервний вивід).

![Скриншот FlipIRFreq на Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Автор** | jsammarco |
| **Версія** | `0.2` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → FlipIRFreq` і задайте `Signal Type` як `CARR` (`10 kHz`–`1 MHz`) або `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Налаштуйте `Frequency` кнопками `Left`/`Right` (`CARR`: натискання ±`100 Hz`, утримання ±`1 kHz`; `PULSE`: натискання ±`0.1 Hz`, утримання ±`1.0 Hz`), `Duty Cycle` (`1%`–`99%`) і `Burst Time` (`1 ms`–`5000 ms` у режимі `BURST` проти `CONT`).
- Виберіть `IR Output` (`AUTO`, `INT` або `EXT` на GPIO `PA7` пін 2) та активуйте `Transmit` (змінюється на `STOP` під час передачі).
- Параметри зберігаються між запусками у `/ext/apps_data/flipirfreq/flipirfreq.settings`.

## Примітки пакету

Надсилає ІЧ-сигнали у режимі несучої частоти або низькочастотних імпульсів із регулюванням частоти, шпаруватості та режиму виводу.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/jsammarco/FlipIRFreq)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← Усі застосунки пакетів](/ua/apps/pack/)
