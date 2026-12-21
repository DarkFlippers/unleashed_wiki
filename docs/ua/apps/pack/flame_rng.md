---
title: "Flame RNG"
description: "Генератор випадкових чисел (RNG) для використання з полум’ям та іншими джерелами ІЧ-випромінювання."
pack: extra
category: "Infrared"
appid: "flame_rng"
lastUpdated: false
original: ["https://github.com/OrionW06/Flame-RNG", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng"]
---
# Flame RNG

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flame_rng.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Генератор випадкових чисел (RNG) для використання з полум’ям та іншими джерелами ІЧ-випромінювання.

![Скриншот Flame RNG на Flipper Zero](/pack/screens/flame_rng.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/flame_rng.fap` |
| **Автор** | OrionW06 |
| **Версія** | `0.3` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flame_rng) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/OrionW06/Flame-RNG" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → Flame RNG` і спрямуйте ІЧ-приймач Flipper на полум'я (наприклад, запальнички) або інше мінливе ІЧ-джерело.
- Зчитуйте коливання ІЧ-сигналу за допомогою екранних елементів керування для генерації випадкових значень, які записуються в `/ext/random_gen`.
- Лише демонстраційний інструмент: ІЧ-ентропія полум'я занадто обмежена для криптографії чи критичних до безпеки задач.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/OrionW06/Flame-RNG)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flame_rng)
- [← Усі застосунки пакетів](/ua/apps/pack/)
