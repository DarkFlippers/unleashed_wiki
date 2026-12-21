---
title: "TagTinker"
description: "Освітній інструмент для вивчення електронних цінників (ESL) на власному обладнанні."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Освітній інструмент для вивчення електронних цінників (ESL) на власному обладнанні.

![Скриншот TagTinker на Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/tagtinker.fap` |
| **Автор** | i12bp8 |
| **Версія** | `2.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → TagTinker`, щоб надсилати ІЧ-команди (`Change Page`, `Diagnostic Page`) або дизерингові зображення `.bmp` (через вебпідготовлювач зображень) на власні ІЧ-цінники ESL.
- Задайте `Page`, `Duration`/`Forever` і `Repeats`, а потім виберіть `>> Transmit <<`; налаштуйте `Width`, `Height` і `Color` (`>> Save <<`, зберігається у `/ext/apps_data/tagtinker`).
- Працюють лише інфрачервоні ESL, що відповідають цифрам 13–16 17-символьного штрих-коду (RF-мітки 2.4 ГГц на кшталт VUSION/Hanshow не підтримуються; `+ Scan NFC` не відрізняє IR від RF).
- Увага: багато ІЧ-цінників ESL зберігають прошивку й адресу в енергозалежній ОЗП — виймання або розряджання батареї може назавжди стерти мітку.
- Опціонально підключіть UART-компаньйон на `TX` (`pin 13`) / `RX` (`pin 14`).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/i12bp8/TagTinker)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← Усі застосунки пакетів](/ua/apps/pack/)
