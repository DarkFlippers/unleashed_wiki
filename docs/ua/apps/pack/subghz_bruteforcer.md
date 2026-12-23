---
title: "Sub-GHz Bruteforcer"
description: "Sub-GHz BruteForcer із прошивки Unleashed."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz BruteForcer із прошивки Unleashed.

![Скриншот Sub-GHz Bruteforcer на Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Автор** | @derskythe & xMasterX |
| **Версія** | `4.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Sub-GHz Bruteforcer`, виберіть протокол/частоту кнопками `Up`/`Down` (типово `CAME 12bit 433MHz`, або `BF existing dump` унизу списку для перебору 1–2 байтів власного `.sub`-файла), налаштуйте кількість повторів для протоколу кнопками `Left`/`Right` і натисніть `OK`.
- На екрані атаки (на паузі): `OK` запускає/зупиняє перебір, `Left`/`Right` зсуває код на `-1`/`+1` (утримуйте для `-50`/`+50`), `Down` повторно надсилає поточний код, коротке натискання `Up` (`Save`) зберігає `.sub`-файл у `/ext/subghz`, а **утримання `Up`** відкриває меню **Extra Settings**.
- У **Extra Settings** (утримуйте `Up` на паузі) змінюйте значення кнопками `Left`/`Right` і натисніть `OK` на `Show Extra`, щоб розкрити всі параметри протоколу (автоматично зберігаються після `Back` у `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`):
- `TimeDelay` (`0`–`255` мс, типово `6`): пауза між переданими кодами (коротша — швидше, довша допомагає повільним приймачам); `Repeats` (`1`–`100`): кількість передач на код (синхронізовано з `Left`/`Right` у головному списку).
- `Te` (`100`–`600` мкс, показується для протоколів із `TE`, як-от Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 або завантажених `.sub`-файлів із `TE`): перевизначає базову тривалість імпульсу при відхиленні частоти генератора; `PT2262Code` (лише для PT2262: `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`): вибирає код кнопки/відчинення, що додається після 8 DIP-перемикачів.

## Примітки пакету

оригінал від Ganapati & xMasterX.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/subghz/bruteforce)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/derskythe/flipperzero-subbrute)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Усі застосунки пакетів](/ua/apps/pack/)
