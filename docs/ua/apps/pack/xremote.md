---
title: "Cross Remote"
description: "Надсилання кількох команд одним натисканням."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Надсилання кількох команд одним натисканням.

![Скриншот Cross Remote на Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/xremote.fap` |
| **Автор** | Leedave |
| **Версія** | `3.5` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → Cross Remote`, виберіть `New Command Chain` і скомбінуйте кроки `Infrared` (`.ir` із `/ext/infrared`), `SubGhz` (`.sub`) та `Pause`.
- Запускайте або редагуйте збережені ланцюжки в `/ext/apps_data/xremote` через `Run Saved Command` або `Edit / Delete Command`.
- Налаштуйте `IR time ms`, `SubG. time ms` (лише кодовані сигнали; RAW відтворюються повністю), `Loop transmit`, `LED FX` і `External IR & 5V on GPIO` (`pin 1`) у Settings.
- Увага: переміщення, перейменування або видалення використаних `.sub`-файлів ламає кроки Sub-GHz в існуючих ланцюжках команд.

## Примітки пакету

Макропульт в один клік: надсилає кілька команд IR/Sub-GHz.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/leedave/flipper-zero-cross-remote)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Усі застосунки пакетів](/ua/apps/pack/)
