---
title: "Telecrane Control"
description: "Надсилає сформовані фрейми на пульти кранів типу Telecrane із модуляцією 2FSK (848,93 / 850,92 МГц)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Надсилає сформовані фрейми на пульти кранів типу Telecrane із модуляцією 2FSK (848,93 / 850,92 МГц).

![Скриншот Telecrane Control на Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Автор** | nmatt0 |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Telecrane Control` і виберіть `Sniff RC` (стрибає по каналах для перехоплення серійного номера активного пульта), `New RC from Serial` або `My RCs`.
- Формат серійного номера: `C` + hex-півбайт каналу (`C0`–`CF`) + 6 десяткових цифр для 3 байтів ID (наприклад, `C8123456` = ch8); канали `ch8` (`848.934 MHz`) і `ch9` (`850.918 MHz`) перевірені в ефірі (крок `1.9843 MHz`).
- У `My RCs` утримуйте `OK` на команді (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) для передачі 2FSK під час утримання; відпускання надсилає короткий хвіст простою (окрім `STOP`).
- Збережені пульти зберігаються в `/ext/apps_data/crane_remote` разом із трасами сесій `debug.log`; підтримується `5V GPIO` (пін 1) для зовнішніх RF-модулів.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/nmatt0/telecrane-contol)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Усі застосунки пакетів](/ua/apps/pack/)
