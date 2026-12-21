---
title: "Mine Sweeper"
description: "Реалізація «Сапера» для Flipper Zero."
pack: base
category: "Games"
appid: "minesweeper_redux"
lastUpdated: false
original: ["https://github.com/squee72564/F0_Minesweeper_Fap", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper"]
---
# Mine Sweeper

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/minesweeper_redux.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Ігри / Puzzle</span>
</div>

Реалізація «Сапера» для Flipper Zero.

![Скриншот Mine Sweeper на Flipper Zero](/pack/screens/minesweeper_redux.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Ігри |
| **Підтека** | `Puzzle` |
| **Шлях на SD** | `/ext/apps/Games/Puzzle/minesweeper_redux.fap` |
| **Автор** | Alexander Rodriguez |
| **Версія** | `1.6` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/minesweeper) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/squee72564/F0_Minesweeper_Fap" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Games → Puzzle → Mine Sweeper`, щоб грати; кути безпечні для старту, а з увімкненим `Ensure Solvable` клітинка `(0,0)` гарантовано розв'язується без вгадування.
- Переміщуйтеся хрестовиною (утримуйте для швидкого руху), натискайте `OK`, щоб відкрити клітинку, та утримуйте `OK` на відкритому числі з відповідною кількістю прапорців, щоб відкрити сусідні клітинки.
- Утримуйте `Back` на закритій клітинці, щоб поставити або зняти прапорець, або утримуйте `Back` на відкритій клітинці, щоб стрибнути до найближчих закритих клітинок.
- Натисніть `Back` для входу в налаштування: `Difficulty`, `Board Width`, `Board Height`, `Ensure Solvable`, `Wrap`, `Feedback` і `Right For Info`.

## Примітки пакету

Стара версія від @panki27 опублікована в офіційному каталозі та буде замінена на версію Redux від @squee72564.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/squee72564/F0_Minesweeper_Fap)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/minesweeper)
- [← Усі застосунки пакетів](/ua/apps/pack/)
