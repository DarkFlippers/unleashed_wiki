---
title: "HTW"
description: "Інфрачервоний пульт керування для кондиціонерів HTW."
pack: extra
category: "Infrared"
appid: "htw_ac_remote"
lastUpdated: false
original: ["https://github.com/sokogen/flipperzero-htw-ac-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote"]
---
# HTW

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/htw_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний / ACs</span>
</div>

Інфрачервоний пульт керування для кондиціонерів HTW.

![Скриншот HTW на Flipper Zero](/pack/screens/htw_ac_remote.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Підтека** | `ACs` |
| **Шлях на SD** | `/ext/apps/Infrared/ACs/htw_ac_remote.fap` |
| **Автор** | sokogen |
| **Версія** | `1.2` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/htw_ac_remote) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/sokogen/flipperzero-htw-ac-remote" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → ACs → HTW` (вертикальний інтерфейс) і спрямуйте ІЧ-світлодіод Flipper на кондиціонер HTW.
- Перемикайте рядки кнопками `Up`/`Down`, кнопки в рядку — `Left`/`Right`, `OK` активує/вибирає, а `Back` повертає або виходить.
- Налаштовуйте `Mode` (`Off`/`Cool`/`Auto`/`Dry`/`Heat`/`Fan`), `Fan` (`Auto`/`Low`/`Med`/`High`), температуру (`17–30°C` через `-`/`+`) та перемикачі (`Swing`, `Turbo`, `Fresh`, `LED`, `Clean`).
- Використовуйте `Timer` (`Left`/`Right` для `0.5h`–`24h`, `OK` для відправки) для автоматичного ввімкнення/вимкнення та активуйте `Save state` у `Setup` для збереження у `/ext/apps_data/htw_ac_remote/state.txt`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/sokogen/flipperzero-htw-ac-remote)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/htw_ac_remote)
- [← Усі застосунки пакетів](/ua/apps/pack/)
