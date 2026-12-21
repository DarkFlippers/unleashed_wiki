---
title: "NFC Comparator"
description: "Інструмент для перевірки відповідності фізичної NFC-картки збереженій цифровій копії."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Інструмент для перевірки відповідності фізичної NFC-картки збереженій цифровій копії.

![Скриншот NFC Comparator на Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Автор** | acegoal07 |
| **Версія** | `2.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → NFC Comparator` і виберіть `Compare Tools` або `Finder Tools`.
- Використовуйте `Select NFC Card`, щоб вибрати `.nfc`-файл із `/ext/nfc`, а потім запустіть `Start Physical` (перевіряє UID, довжину UID, протокол) або `Start Digital` (додатково порівнює дані NFC).
- Використовуйте `Finder Tools`, щоб знайти відповідні збережені `.nfc`-файли для відсканованої фізичної карти або знайти цифрові дублікати (включно з частковими збігами з однаковим UID і >80% збігом даних).
- Відкрийте `Settings`, щоб увімкнути або вимкнути `Recursive Search` (типово ввімкнено) для сканування підпапок у `/ext/nfc`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← Усі застосунки пакетів](/ua/apps/pack/)
