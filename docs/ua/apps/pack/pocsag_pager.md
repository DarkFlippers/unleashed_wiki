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

- Відкрийте `Apps → Sub-GHz → POCSAG Pager` для приймання трафіку POCSAG (типово `439.9875 MHz`) або налаштуйте `Frequency` і `Hopping`.
- Для передачі задайте `Freq (OK:edit)`, `RIC`, `Speed (baud)` (`512`/`1200`/`2400`), `Type`, `Polarity` і `Text`, а потім виберіть `>> Send Message <<`.
- Зберігайте або завантажуйте `.txt`-пресети в `/ext/apps_data/pocsag_pager/presets` через `Presets (SD)` і `[+] Save Current` (підтримується внутрішній і зовнішній CC1101).

## Примітки пакету

Покращений декодер від htotoo.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/xMasterX/flipper-pager)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pocsag_pager)
- [← Усі застосунки пакетів](/ua/apps/pack/)
