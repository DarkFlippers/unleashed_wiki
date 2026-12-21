---
title: "Frequency Analyzer"
description: "Аналізатор частот Sub-GHz, винесений із прошивки Unleashed, із підтримкою зовнішніх модулів CC1101."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Аналізатор частот Sub-GHz, винесений із прошивки Unleashed, із підтримкою зовнішніх модулів CC1101.

![Скриншот Frequency Analyzer на Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Analyzers` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Автор** | bolknote |
| **Версія** | `1.3` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/hangman) |

## Як користуватися

- Відкрийте `Apps → Sub-GHz → Analyzers → Frequency Analyzer` і натисніть кнопку на сусідньому Sub-GHz передавачі, щоб виміряти його частоту й рівень сигналу.
- За бажанням підключіть зовнішній CC1101 через `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` і `5V GPIO (pin 1)`; власні списки завантажуються з `/ext/subghz/assets/setting_user`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Усі застосунки пакетів](/ua/apps/pack/)
