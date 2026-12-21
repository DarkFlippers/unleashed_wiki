---
title: "Varta"
description: "Застосунок для роботи з ключами та зчитувачами «Варта-М»."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Застосунок для роботи з ключами та зчитувачами «Варта-М».

![Скриншот Varta на Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | RFID |
| **Шлях на SD** | `/ext/apps/RFID/varta.fap` |
| **Автор** | mishamyte |
| **Версія** | `1.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → RFID → Varta` і виберіть `Read`, приклавши брелок Varta-M (`АКД-2020М`) до задньої панелі Flipper, щоб перевірити його ID і прихований маркер захисту від копіювання.
- Read повідомляє `Genuine key`, `Unprotected clone` (звичайна копія EM4100, яка не відчинить двері), `Not a Varta key` або `Not an EM4100`.
- Використовуйте `Add Manually`, щоб відновити повноцінний робочий ключ лише за номером ID, надрукованим на брелоку.
- Запускайте `Emulate` для відчинення сумісних домофонів, `Info` для перегляду полів або `Save T5577 Dump`, щоб записати дамп `.rfid` у `/ext/lfrfid`.

## Примітки пакету

Читання, визначення та емуляція домофонних ключів Варта-М (Varta-M), відновлення робочого ключа за номером на брелоку та перевірка запитів зчитувача.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/varta)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← Усі застосунки пакетів](/ua/apps/pack/)
