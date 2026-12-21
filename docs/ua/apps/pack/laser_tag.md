---
title: "Laser Tag"
description: "Гра в лазертаг для Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Ігри / Arcade</span>
</div>

Гра в лазертаг для Flipper Zero.

![Скриншот Laser Tag на Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Ігри |
| **Підтека** | `Arcade` |
| **Шлях на SD** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Автор** | @RocketGod-git & @jamisonderek |
| **Версія** | `2.3` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/laser_tag) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Games → Arcade → Laser Tag` на Flipper учасників і натискайте `Left`/`Right`, щоб вибрати червону або синю команду.
- Спрямуйте ІЧ-трансивер на суперників і натискайте `OK` для пострілу, `Down` для перезаряджання, коли закінчаться набої, та `Back` для виходу.
- Підключайте на гарячу зовнішній ІЧ-бластер GPIO (наприклад, Rabbit Labs Masta-Blasta на `5V` пін 1 / `A7` пін 2) у будь-який момент гри, щоб змінити зброю.
- Скануйте RFID-бонуси боєприпасів `T5577`/`EM4100`: `13 37 00 FD 0A` (універсальний), `13 37 A1 FD 0A` (Червоні) або `13 37 B2 FD 0A` (Сині) — змініть останній байт, щоб задати кількість поповнення.

## Примітки пакету

Працює через інфрачервоний порт (IR).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/laser_tag)
- [← Усі застосунки пакетів](/ua/apps/pack/)
