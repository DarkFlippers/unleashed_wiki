---
title: "IconEdit"
description: "Малювання та редагування 1-бітних піксельних іконок прямо на Flipper Zero зі збереженням на SD-карту."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти / Editors</span>
</div>

Малювання та редагування 1-бітних піксельних іконок прямо на Flipper Zero зі збереженням на SD-карту.

![Скриншот IconEdit на Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Підтека** | `Editors` |
| **Шлях на SD** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Автор** | Roberto De Feo |
| **Версія** | `0.7.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/iconedit) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Editors → IconEdit`, щоб створювати або редагувати статичні й анімовані 1-бітні іконки до `128×64` (полотно з прокруткою, якщо >32 пкс) за допомогою пікселів, ліній, кіл і прямокутників.
- Керуйте кадрами анімації (вставка, дублювання, видалення, частота кадрів) та переглядайте анімацію з відтворенням/паузою, зумом і покроковим перемиканням кадрів.
- Відкривайте файли `.png` або `.bmx` і зберігайте як `.png`, багатокадровий `.c`, `.bmx` або `.xbm` у `/ext/apps_data/iconedit/` (анімації експортуються пронумерованими `.png`/`.xbm` у підпапці).
- Надсилайте `.c`-іконки безпосередньо на ПК через USB (або отримуйте бінарні `.png`/`.bmx` через Python-помічник із репозиторію), не виймаючи SD-карту.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/rdefeo/iconedit)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/iconedit)
- [← Усі застосунки пакетів](/ua/apps/pack/)
