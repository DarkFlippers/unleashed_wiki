---
title: "Pokemon Trade Tool"
description: "Обмін покемонами між Flipper Zero та Game Boy із підтримкою неяпонських версій ігор 1-го та 2-го поколінь."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Обмін покемонами між Flipper Zero та Game Boy із підтримкою неяпонських версій ігор 1-го та 2-го поколінь.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Автор** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Версія** | `[2, 3]` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/pokemon) |

## Як користуватися

- Підключіть link-кабель Game Boy до налаштовуваних пінів GPIO Flipper і призначте `SI`/`SO` у `Select EXT Pinout`.
- Відкрийте `Apps → GPIO → Pokemon Trade Tool`, виберіть `Gen I (R/B/Y non-JPN)` або `Gen II (G/S/C non-JPN)` і налаштуйте `Select Types`, `Select Moves` та стать.
- Виберіть `Trade PKMN` для обміну з Game Boy або `Reset Connection`, якщо зв'язок потребує перезапуску.

## Примітки пакету

Оновлення від R4g3D.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Усі застосунки пакетів](/ua/apps/pack/)
