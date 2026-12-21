---
title: "POCSAG Pager"
description: "Прийом і передача повідомлень POCSAG 512/1200/2400 на частотах, підтримуваних CC1101."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Прийом і передача повідомлень POCSAG 512/1200/2400 на частотах, підтримуваних CC1101.

![Скриншот POCSAG Pager на Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Автор** | @xMasterX & @Shmuma |
| **Версія** | `2.0` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/pocsag_pager) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → POCSAG Pager`, щоб декодувати POCSAG `512`/`1200`/`2400` бод (2FSK, девіація 9.5 кГц; типово DAPNET `439.9875 MHz`) або налаштувати `Frequency` і `Hopping` (внутрішній чи зовнішній CC1101).
- Для передачі задайте `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity` і `Text`, а потім виберіть `>> Send Message <<`.
- Зберігайте або викликайте пресети `.txt` у `/ext/apps_data/pocsag_pager/presets` через `Presets (SD)` і `[+] Save Current`.
- Додавайте власні частоти прийому, створивши `/ext/pocsag/settings.txt` із незакоментованими 9-значними рядками на кшталт `Frequency: 433000000` (додаються в кінець списку частот).

## Примітки пакету

Покращений декодер від htotoo.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xMasterX/flipper-pager)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pocsag_pager)
- [← Усі застосунки пакетів](/ua/apps/pack/)
