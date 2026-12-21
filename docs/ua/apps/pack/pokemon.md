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

![Скриншот Pokemon Trade Tool на Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Автор** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Версія** | `[2, 3]` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/pokemon) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть кабель зв'язку Game Boy Color (або модуль GB Link) до GPIO Flipper і призначте `SI`/`SO` у пункті `Select EXT Pinout`.
- Відкрийте `Apps → GPIO → Pokemon Trade Tool` і виберіть `Gen I (R/B/Y non-JPN)` або `Gen II (G/S/C non-JPN)` — НЕ обмінюйтеся з японськими картриджами через ризик пошкодження або стирання збережень.
- Налаштуйте покемона, прізвисько, рівень, атаки, EV/IV, ім'я/ID тренера, типи Gen I або предмет у руках, шайні-статус, стать, покерус і форму Аноуна для Gen II.
- Запустіть `Trade PKMN` (обміняні покемони залишаються в пам'яті Flipper, тож можна вийти, відредагувати їх і повернути назад) або скористайтеся `Reset Connection` для перезапуску з'єднання.

## Примітки пакету

Оновлення від R4g3D.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Усі застосунки пакетів](/ua/apps/pack/)
